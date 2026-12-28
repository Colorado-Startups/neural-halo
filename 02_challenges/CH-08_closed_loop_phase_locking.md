# CH-08: Ultra-Low-Latency Closed-Loop Phase Locking

## Problem Statement

Memory consolidation during slow-wave sleep (`~1 Hz`) and gamma entrainment (`40 Hz`) depend on delivering feedback precisely aligned to real-time oscillation phase. Late or jittery triggers disrupt sleep or reduce signal locking.

## Current State

Jan Born, Northwestern, and Elemind demonstrated real-time acoustic phase-locked stimulation for slow-wave sleep and sleep-onset alpha disruption. MIT Picower (Li-Huei Tsai) and Cognito Therapeutics investigate `40 Hz` sensory GENUS entrainment (HOPE Phase 3 mild-subgroup findings).

## Target Goal

Design a sub-20 ms on-device phase-estimation spec *(design goal)* pairing endpoint-corrected Hilbert or PLL filters with mandatory acoustic `< 85 dB SPL` caps and photosensitive epilepsy opt-out for any `40 Hz` visual flicker (`CH-01`).

## How to Contribute

- Benchmark causal phase-tracking algorithms on synthetic oscillatory EEG inside `03_hardware/neural_simulator/`.
- Document sleep-disruption failure modes when phase confidence drops.
