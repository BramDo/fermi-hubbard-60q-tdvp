#!/usr/bin/env julia

# ITensorMPS TDVP reference for the 1D Fermi-Hubbard Hamiltonian.
#
# This is a Hamiltonian TDVP reference, closer to the paper's classical
# comparison route than the quimb staged-circuit MPS reference. It intentionally
# writes the same observable JSON shape consumed by summarize_ibm_staged_results.py.

using Dates
using ITensors
using ITensorMPS
using JSON
using LinearAlgebra
using Printf

struct RunConfig
    sites::Int
    steps::Int
    dt::Float64
    hopping::Float64
    interaction_u::Float64
    chemical_potential::Float64
    shots::Int
    twirls::Int
    vacancy_site::Union{Nothing,Int}
    circuit_family::String
end

function getarg(args::Vector{String}, name::String, default=nothing)
    for i in eachindex(args)
        if args[i] == name
            i == length(args) && error("Missing value after $name")
            return args[i + 1]
        end
    end
    return default
end

hasflag(args::Vector{String}, name::String) = any(==(name), args)

function parse_int_list(value::String)
    return [parse(Int, strip(item)) for item in split(value, ",") if !isempty(strip(item))]
end

function load_config(path::String)
    raw = JSON.parsefile(path)
    mitigation = get(raw, "mitigation", Dict{String,Any}())
    return RunConfig(
        Int(raw["sites"]),
        Int(raw["steps"]),
        Float64(raw["dt"]),
        Float64(get(raw, "hopping", 1.0)),
        Float64(get(raw, "interaction_u", -2.0)),
        Float64(get(raw, "chemical_potential", 0.0)),
        Int(get(raw, "shots", 4096)),
        Int(get(raw, "twirls", get(mitigation, "twirl_randomizations", 1))),
        raw["vacancy_site"] === nothing ? nothing : Int(raw["vacancy_site"]),
        String(get(raw, "circuit_family", "unknown")),
    )
end

function config_dict(cfg::RunConfig)
    return Dict(
        "sites" => cfg.sites,
        "steps" => cfg.steps,
        "dt" => cfg.dt,
        "hopping" => cfg.hopping,
        "interaction_u" => cfg.interaction_u,
        "chemical_potential" => cfg.chemical_potential,
        "shots" => cfg.shots,
        "twirls" => cfg.twirls,
        "vacancy_site" => cfg.vacancy_site,
        "measured" => false,
        "circuit_family" => cfg.circuit_family,
    )
end

function neel_state(cfg::RunConfig)
    state = Vector{String}(undef, cfg.sites)
    for site0 in 0:(cfg.sites - 1)
        if cfg.vacancy_site !== nothing && site0 == cfg.vacancy_site
            state[site0 + 1] = "Emp"
        elseif iseven(site0)
            state[site0 + 1] = "Up"
        else
            state[site0 + 1] = "Dn"
        end
    end
    return state
end

function hubbard_opsum(cfg::RunConfig)
    os = OpSum()
    for i in 1:cfg.sites
        if cfg.interaction_u != 0.0
            os += cfg.interaction_u, "Nupdn", i
        end
        if cfg.chemical_potential != 0.0
            os += -cfg.chemical_potential, "Ntot", i
        end
    end
    for i in 1:(cfg.sites - 1)
        os -= cfg.hopping, "Cdagup", i, "Cup", i + 1
        os -= cfg.hopping, "Cdagup", i + 1, "Cup", i
        os -= cfg.hopping, "Cdagdn", i, "Cdn", i + 1
        os -= cfg.hopping, "Cdagdn", i + 1, "Cdn", i
    end
    return os
end

function tdvp_evolve(cfg::RunConfig; maxdim::Int, cutoff::Float64, nsite::Int, tdvp_time_step::Float64)
    sites = siteinds("Electron", cfg.sites; conserve_qns=true)
    psi0 = MPS(sites, neel_state(cfg))
    H = MPO(hubbard_opsum(cfg), sites)
    total_time = cfg.steps * cfg.dt
    if total_time == 0.0
        return psi0
    end
    if tdvp_time_step <= 0.0
        error("--tdvp-time-step must be positive")
    end
    nsteps_float = total_time / tdvp_time_step
    nsteps = round(Int, nsteps_float)
    if !isapprox(nsteps_float, nsteps; atol=1e-10, rtol=1e-10)
        error("total_time=$(total_time) must be an integer multiple of tdvp_time_step=$(tdvp_time_step)")
    end
    return tdvp(
        H,
        -im * total_time,
        psi0;
        time_step=-im * tdvp_time_step,
        cutoff=cutoff,
        maxdim=maxdim,
        nsite=nsite,
        outputlevel=0,
    )
end

function real_vec(values)
    return [Float64(real(value)) for value in values]
end

function safe_correlation_matrix(psi, op1::String, op2::String)
    return real.(correlation_matrix(psi, op1, op2))
end

function observable_profile(cfg::RunConfig, psi; maxdim::Int, cutoff::Float64, elapsed::Float64, nsite::Int, tdvp_time_step::Float64, include_nn::Bool)
    nup = real_vec(expect(psi, "Nup"))
    ndn = real_vec(expect(psi, "Ndn"))
    double_occ = real_vec(expect(psi, "Nupdn"))

    site_rows = Vector{Dict{String,Any}}()
    for site0 in 0:(cfg.sites - 1)
        up = nup[site0 + 1]
        down = ndn[site0 + 1]
        push!(
            site_rows,
            Dict(
                "site" => site0,
                "n_up" => up,
                "n_down" => down,
                "charge" => up + down,
                "spin" => up - down,
                "double_occupancy" => double_occ[site0 + 1],
            ),
        )
    end

    charges = [row["charge"] for row in site_rows]
    spins = [row["spin"] for row in site_rows]
    doubles = [row["double_occupancy"] for row in site_rows]
    parity = [iseven(i) ? 1.0 : -1.0 for i in 0:(cfg.sites - 1)]

    nn_charge = nothing
    nn_spin = nothing
    if include_nn
        cntot = safe_correlation_matrix(psi, "Ntot", "Ntot")
        csz = safe_correlation_matrix(psi, "Sz", "Sz")
        nn_charge = [Float64(cntot[i, i + 1]) for i in 1:(cfg.sites - 1)]
        nn_spin = [Float64(4.0 * csz[i, i + 1]) for i in 1:(cfg.sites - 1)]
    end

    global_values = Dict(
        "total_charge" => Float64(sum(charges)),
        "total_spin" => Float64(sum(spins)),
        "mean_double_occupancy" => Float64(sum(doubles) / length(doubles)),
        "vacancy_charge" => cfg.vacancy_site === nothing ? nothing : Float64(charges[cfg.vacancy_site + 1]),
        "staggered_charge" => Float64(sum(parity .* (charges .- sum(charges) / length(charges))) / length(charges)),
        "staggered_spin" => Float64(sum(parity .* spins) / length(spins)),
        "mean_nn_charge_correlation" => nn_charge === nothing ? nothing : Float64(sum(nn_charge) / length(nn_charge)),
        "mean_nn_spin_correlation" => nn_spin === nothing ? nothing : Float64(sum(nn_spin) / length(nn_spin)),
    )

    return Dict(
        "reference_kind" => "itensormps_tdvp_fermi_hubbard_hamiltonian",
        "reference_source" => "itensormps_tdvp_reference.jl",
        "claim_boundary" => "ITensorMPS TDVP Hamiltonian reference for local Fermi-Hubbard observables. This is not the Q-CTRL paper baseline until convergence to the requested chi/time-step tolerance is demonstrated.",
        "config" => config_dict(cfg),
        "tdvp" => Dict(
            "library" => "ITensorMPS.jl",
            "itensors_version" => string(pkgversion(ITensors)),
            "itensormps_version" => string(pkgversion(ITensorMPS)),
            "maxdim_requested" => maxdim,
            "maxlinkdim_observed" => maxlinkdim(psi),
            "cutoff" => cutoff,
            "nsite" => nsite,
            "tdvp_time_step" => tdvp_time_step,
            "total_time" => cfg.steps * cfg.dt,
            "elapsed_seconds" => elapsed,
            "created_at" => string(now(UTC)),
        ),
        "site_rows" => site_rows,
        "nearest_neighbor_charge_correlation" => nn_charge,
        "nearest_neighbor_spin_correlation" => nn_spin,
        "global" => global_values,
    )
end

function write_json(path::String, data)
    open(path, "w") do io
        JSON.print(io, data, 2)
        println(io)
    end
end

function write_csv(path::String, profile)
    open(path, "w") do io
        println(io, "site,n_up,n_down,charge,spin,double_occupancy")
        for row in profile["site_rows"]
            @printf(
                io,
                "%d,%.17g,%.17g,%.17g,%.17g,%.17g\n",
                row["site"],
                row["n_up"],
                row["n_down"],
                row["charge"],
                row["spin"],
                row["double_occupancy"],
            )
        end
    end
end

function occupation_rmse(a, b)
    diffs = Float64[]
    for (ra, rb) in zip(a["site_rows"], b["site_rows"])
        push!(diffs, ra["n_up"] - rb["n_up"])
        push!(diffs, ra["n_down"] - rb["n_down"])
    end
    return sqrt(sum(abs2, diffs) / length(diffs))
end

function write_summary(path::String, profiles, json_paths)
    open(path, "w") do io
        println(io, "# ITensorMPS TDVP Reference Summary")
        println(io)
        println(io, "Hamiltonian TDVP reference for the 1D Fermi-Hubbard model using `Electron` sites.")
        println(io, "This is closer to the paper-style classical route than the staged-circuit quimb reference, but it is paper-grade only after convergence is demonstrated.")
        println(io)
        println(io, "| maxdim | observed maxlinkdim | cutoff | tdvp dt | elapsed s | occupation RMSE vs previous | JSON |")
        println(io, "|---:|---:|---:|---:|---:|---:|---|")
        previous = nothing
        for (profile, json_path) in zip(profiles, json_paths)
            tdvp_meta = profile["tdvp"]
            delta = previous === nothing ? nothing : occupation_rmse(profile, previous)
            delta_text = delta === nothing ? "" : string(delta)
            @printf(
                io,
                "| %d | %d | %.3e | %.17g | %.3f | %s | `%s` |\n",
                tdvp_meta["maxdim_requested"],
                tdvp_meta["maxlinkdim_observed"],
                tdvp_meta["cutoff"],
                tdvp_meta["tdvp_time_step"],
                tdvp_meta["elapsed_seconds"],
                delta_text,
                json_path,
            )
            previous = profile
        end
    end
end

function main()
    args = ARGS
    if hasflag(args, "--help") || hasflag(args, "-h")
        println("Usage: itensormps_tdvp_reference.jl --config <advantage_scale_config.json> --outdir <dir> [options]")
        println()
        println("Options:")
        println("  --maxdims <list>                Comma-separated TDVP max bond dimensions, default 64,128")
        println("  --cutoff <float>                TDVP truncation cutoff, default 1e-10")
        println("  --nsite <int>                   TDVP update site count, default 2")
        println("  --tdvp-time-step <float>        Real-time TDVP step; default config dt")
        println("  --skip-nearest-neighbor-correlations")
        return
    end
    config_path = getarg(args, "--config")
    outdir = getarg(args, "--outdir")
    config_path === nothing && error("Required: --config <advantage_scale_config.json>")
    outdir === nothing && error("Required: --outdir <output directory>")
    maxdims = parse_int_list(String(getarg(args, "--maxdims", "64,128")))
    cutoff = parse(Float64, String(getarg(args, "--cutoff", "1e-10")))
    nsite = parse(Int, String(getarg(args, "--nsite", "2")))
    tdvp_time_step_arg = getarg(args, "--tdvp-time-step", nothing)
    include_nn = !hasflag(args, "--skip-nearest-neighbor-correlations")

    cfg = load_config(String(config_path))
    tdvp_time_step = tdvp_time_step_arg === nothing ? cfg.dt : parse(Float64, String(tdvp_time_step_arg))
    mkpath(String(outdir))

    profiles = Any[]
    json_paths = String[]
    for (idx, maxdim) in enumerate(maxdims)
        started = time()
        psi = tdvp_evolve(cfg; maxdim=maxdim, cutoff=cutoff, nsite=nsite, tdvp_time_step=tdvp_time_step)
        elapsed = time() - started
        profile = observable_profile(
            cfg,
            psi;
            maxdim=maxdim,
            cutoff=cutoff,
            elapsed=elapsed,
            nsite=nsite,
            tdvp_time_step=tdvp_time_step,
            include_nn=include_nn,
        )
        suffix = idx == length(maxdims) ? "" : "_chi$(maxdim)"
        json_path = joinpath(String(outdir), "itensormps_tdvp_observables$(suffix).json")
        csv_path = joinpath(String(outdir), "itensormps_tdvp_observables$(suffix).csv")
        write_json(json_path, profile)
        write_csv(csv_path, profile)
        push!(profiles, profile)
        push!(json_paths, json_path)
        println("Wrote $json_path")
        println("Wrote $csv_path")
    end
    summary_path = joinpath(String(outdir), "itensormps_tdvp_summary.md")
    write_summary(summary_path, profiles, json_paths)
    println("Wrote $summary_path")
end

main()
