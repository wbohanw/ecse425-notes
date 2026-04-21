# ECSE 425 — Exam-Ready Study Guide

Condensed from the 11 lecture PDF, with gaps filled from H&P Ch. 3–5 to cover every topic that appears on past finals. Written so that once you finish reading and working the small examples, you can sit down and solve the exam problems.

Organized by **exam topic, in the order exam questions typically appear**. Formulas are boxed. Worked patterns show exactly how to lay out answers.

---

## Table of Contents

1. [Performance & Amdahl's Law](#1-performance--amdahls-law)
2. [Cost, Area & Die Yield](#2-cost-area--die-yield)
3. [Memory Hierarchy: Caches (single level)](#3-memory-hierarchy-caches-single-level)
4. [Multi-level Caches](#4-multi-level-caches)
5. [Virtual Memory, TLB & VIPT](#5-virtual-memory-tlb--vipt)
6. [Pipelining: MIPS 5-stage](#6-pipelining-mips-5-stage)
7. [Pipeline Hazards & Forwarding](#7-pipeline-hazards--forwarding)
8. [MIPS Floating-Point Pipeline](#8-mips-floating-point-pipeline)
9. [Branch Prediction](#9-branch-prediction)
10. [Loop Unrolling & Scheduling](#10-loop-unrolling--scheduling)
11. [Dynamic Scheduling — Tomasulo (no speculation)](#11-dynamic-scheduling--tomasulo-no-speculation)
12. [Hardware Speculation — Tomasulo + ROB](#12-hardware-speculation--tomasulo--rob)
13. [Superscalar & VLIW](#13-superscalar--vliw)
14. [Multithreading: CGMT, FGMT, SMT](#14-multithreading-cgmt-fgmt-smt)
15. [Vector Architectures: Convoys, Chimes, Chaining](#15-vector-architectures-convoys-chimes-chaining)
16. [SIMD & GPUs](#16-simd--gpus)
17. [Exam Formula Sheet](#17-exam-formula-sheet)
18. [Exam Attack Plan (what to do in the exam room)](#18-exam-attack-plan)

---

## 1. Performance & Amdahl's Law

### Core formula

> **CPU time = IC × CPI × CT**
>
> where IC = instruction count, CPI = cycles per instruction, CT = clock period (1/freq).

If memory hierarchy causes stalls, decompose CPI:

> **CPI_total = CPI_base + avg stall cycles per instruction**
>
> **ASCPI = (mem accesses / inst) × (AMAT − hit time)**
>
> where `(mem accesses / inst) = 1 + fraction of loads+stores` (every instruction fetches; some also access data).

### Speedup

> **Speedup = T_old / T_new**

### Amdahl's Law

> **Speedup_overall = 1 / ((1 − F) + F/S)**
>
> F = fraction of *original time* affected by the enhancement. S = local speedup of that fraction.

**Using Amdahl backward** — "what S do I need for overall speedup X?"
Solve `1/X = (1 − F) + F/S` → `S = F / (1/X − (1 − F))`.

**Finding F from stall cycles:** if stalls contribute Y cycles out of Z total, `F = Y/Z`.

### Worked pattern (W26 midterm Q7 style)

Given base CPI = 1.33, memory adds 4.67 stall cycles/instr, want overall speedup 2:
```
T_current = IC × (1.33 + 4.67) × CT = IC × 6 × CT
F = 4.67/6 = 0.778
1/2 = (1 − 0.778) + 0.778/S  →  S = 0.778 / 0.278 = 2.80
```
Sanity: enhanced CPI = 1.33 + 4.67/2.80 = 3.0, speedup = 6/3 = 2 ✓.

### Things they love to ask

- "Speedup of enhanced over ideal" → compare `CPU_time_enhanced / CPU_time_ideal`.
- "Amdahl's law sets an upper bound" → with F < 1, max speedup = 1/(1−F) even as S → ∞.

---

## 2. Cost, Area & Die Yield

Only appears on some exams (W26 midterm had it). Memorize these three formulas.

> **Dies per wafer = π × (d/2)² / A_die − π × d / √(2 × A_die)**
>
> d = wafer diameter, A_die = die area. Second term accounts for edge dies that are cut off.

> **Die yield = wafer yield / (1 + defect_density × A_die)^N**
>
> N = process complexity factor. Use A_die in cm². defect_density is defects/cm².

> **Cost per die = Cost per wafer / (Dies per wafer × Die yield)**

### Worked pattern

8-core chip, per core 2 mm², plus 0.75 mm² L2/core, plus 28.5 mm² shared L3, on 200 mm wafer at $4000/wafer, 22 nm (N=12), defects 0.04/cm², wafer yield 1:
```
A_die = 2·8 + 0.75·8 + 28.5 = 50.5 mm² = 0.505 cm²
Dies/wafer = π·(100)²/50.5 − π·200/√(101) = 622 − 62.5 ≈ 553
Die yield = 1/(1 + 0.04·0.505)^12 = 1/(1.0202)^12 ≈ 0.787
Cost = 4000 / (553 · 0.787) = $9.19 per die
```

**Remember units:** defect density is per cm², so A_die goes in cm² in the yield formula.

---

## 3. Memory Hierarchy: Caches (single level)

### Address decomposition

For a cache of size C, associativity W (ways), block size B:

```
#sets    = C / (W · B)
offset bits = log2(B)
index bits  = log2(#sets)
tag bits    = addr_bits − index − offset
```

**Direct-mapped** means W=1. **Fully associative** means #sets=1 (no index).

### Write policies

| Choice | On write hit | On write miss |
|---|---|---|
| **Write-through** | Write cache + next level | Usually **no-write-allocate** (just write to next level) |
| **Write-back** | Write cache only, mark *dirty* | Usually **write-allocate** (fetch block, then write cache) |

*Why the pairings?* WT+NWA saves a fetch when data is never read. WB+WA keeps cache authoritative and avoids multiple memory writes to the same block.

**Dirty-bit consequence:** on eviction of a dirty WB block, write it back to next level. Many exam bandwidth questions hinge on this.

### Block replacement

- **Random** — cheap, surprisingly decent.
- **LRU** — best for small sets; expensive for high associativity.
- **FIFO/Round-robin** — approximation of LRU.

### AMAT — the single most-asked formula

> **AMAT = HitTime + MissRate × MissPenalty**

### Cache miss categories ("3 C's")

- **Compulsory** (cold): first access ever.
- **Capacity**: working set > cache; even fully-associative would miss.
- **Conflict**: collisions in a non-fully-associative cache.

Knobs:
- ↑ block size → fewer compulsory, more conflict, higher miss penalty.
- ↑ associativity → fewer conflict, longer hit time.
- ↑ cache size → fewer capacity, more area/power.
- ↑ ways → cache-hit latency ↑.

### Reducing miss penalty / rate (name-drop list)

- **Write buffer** (hides WT store latency; exam will say "stalls X% of the time").
- **Critical word first / early restart**.
- **Non-blocking cache** / hit-under-miss.
- **Victim cache** (small FA cache for recent evictions).
- **Way prediction**.
- **Hardware prefetching** (stream buffers).
- **Compiler-controlled prefetching** (loop tiling, loop interchange).

### Structural-hazard stall on unified cache

If a unified L1 handles both fetch and data:
> stall = 1 per data-access instruction (because fetch conflicts with load/store on the same port).

So: `CPI_mem = data_frac × extra_stall` on top of the AMAT. Seen in W17 final Q2.

---

## 4. Multi-level Caches

Two rates you must distinguish:

> **Local miss rate** = misses at this level / accesses at this level
>
> **Global miss rate** = misses at this level / *CPU* accesses

For L2: `global_MR_L2 = local_MR_L1 × local_MR_L2`.

### Multi-level AMAT

> **AMAT = HT_L1 + MR_L1 × (HT_L2 + MR_L2 × MP_L2)**
>
> with MR at each level meaning *local* miss rate at that level.

### Handling split L1 correctly

`frac_I = 1/(1+LS)` , `frac_D = LS/(1+LS)` where `LS = loads+stores fraction of instructions`. Combine:

> **AMAT_total = frac_I × AMAT_I + frac_D × AMAT_D**

### Inclusion / Exclusion

- **Inclusive:** L2 contains a superset of L1. Invalidations from bus snooping are simpler. L2 eviction forces L1 invalidation.
- **Exclusive:** data lives in exactly one level. Uses cache more efficiently. L1 evictions pushed to L2.

### Write-through vs write-back between levels — bandwidth questions

When exams ask "how many bytes move on this access?", draw the data flow:

1. **Read miss in L1 that hits in L2, replacing a dirty L1 block (L2 is WT):**
   - L1 → L2: 64 B (WB of dirty)
   - L2 → memory: 64 B (WT propagates dirty write)
   - L2 → L1: 64 B (fill)
   - L1 → CPU: 4 B (requested word)
   - **= 3·64 + 4 = 196 B**

2. **Write miss in L1 that hits in L2 (L1 block replaced is dirty, L1 WB-WA, L2 WT-WA):**
   - CPU → L1: 4 B (write)
   - L1 → L2: 64 B (WB dirty)
   - L2 → mem: 64 B (WT propagation of the update just made)
   - L2 → L1: 64 B (WA fill)
   - **= 196 B**

**Trick:** if L2 is write-through, L2 can never hold a dirty block. If the question says "L2 block replaced is dirty" and L2 is WT, call it out as an error (W26 midterm Q15 does this).

### AMAT with write-through L2 and a write buffer (W17 final Q2)

```
AMAT_L2-read  = HT_L2 + MR_L2 × MP_L2-read
AMAT_L2-write = HT_L2 + (1 − buffer_hide) × MP_L2-write
AMAT_L1D     = HT_L1D + MR_L1D × (AMAT_L2-read + DR × AMAT_L2-write)
```
DR = dirty rate of evicted blocks (because write-backs only happen on dirty evictions).

---

## 5. Virtual Memory, TLB & VIPT

### Address sizes

- **Virtual address:** what the CPU emits. E.g., 48 bits → 256 TB VA space.
- **Physical address:** how memory is actually addressed. E.g., 96 GB RAM → 37-bit PA (`log2(96·2³⁰) ≈ 37`).
- **Page offset bits:** `log2(page size)`. 8 KB page → 13 offset bits.
- **VPN bits** = VA − page offset; **PPN bits** = PA − page offset.

### TLB

A small cache of recent VPN → PPN translations. TLB miss → walk the page table, refill.

**Steps on a memory access (typical VIPT-WB-WA L1, WT L2):**
1. TLB and L1 access in parallel — L1 indexed by the **page offset bits** only (index must fit in offset so VIPT is safe).
2. TLB hit: produces PPN. TLB miss: walk page table, install, then produce PPN.
3. Compare PPN to L1 tags. Hit: done. Miss: if block dirty, write back; then access L2.
4. L2 access hits or goes to memory; block filled into L1.

### VIPT constraint ("synonym problem")

To avoid two virtual addresses mapping to two different cache sets for the same physical line, the index must come entirely from the page offset:

> **log2(sets) + log2(block size) ≤ log2(page size)**
>
> equivalently: **(cache size / associativity) ≤ page size**

So if page size is fixed and cache is too big for one way to fit in a page, **increase associativity** to shrink each way. (W26 midterm Q8: 64 KB L1 with 8 KB page → need ≥ 8-way.)

### Precise exceptions

Means: when an exception occurs on instruction I, all instructions before I have completed, none after have made any visible change. Critical for VM (page fault must be restartable) and for speculation (flush newer, take exception on oldest in ROB).

**Without precise exceptions** in a VM system, a page fault on a load might be handled after some later instruction already changed state → wrong restart.

---

## 6. Pipelining: MIPS 5-stage

Stages: **IF → ID → EX → MEM → WB**.

- **IF:** fetch instruction, PC ← PC+4.
- **ID:** decode, read registers, sign-extend, **branch resolved here (in MIPS)**.
- **EX:** ALU op / effective address.
- **MEM:** load/store memory access.
- **WB:** write register file.

Ideal CPI = 1. Speedup over non-pipelined = (roughly) # stages, minus hazards and stage imbalance.

### Ideal vs actual clock period

> **CT_pipelined ≥ max(stage delay) + pipeline register setup + clock skew**

Reasons actual CT exceeds ideal:
1. **Pipeline register setup/hold + skew** overhead.
2. **Unbalanced stages** — the slowest stage dictates CT; faster stages idle part of each cycle.

---

## 7. Pipeline Hazards & Forwarding

### Three kinds

1. **Structural** — two insts want the same hardware. Solved by duplication (split I/D cache, dual-port regfile) or by stalling.
2. **Data**
   - **RAW** (true dep): j reads what i writes.
   - **WAR** (anti): j writes what i reads. Impossible in simple in-order, possible with OoO.
   - **WAW** (output): j writes what i writes. Same.
3. **Control** — branches.

### Forwarding (bypassing)

EX/MEM → EX input, MEM/WB → EX input, MEM/WB → MEM input.
Eliminates most RAW stalls. **Exception: load-use** (load followed immediately by dependent ALU) still needs 1 bubble, because the data isn't available until end of MEM.

### Drawing pipeline diagrams (exam expectation)

Use letters per cycle:
```
F D X M W            ← normal
F D s s X M W        ← stall (wait for operand)
F D X M1 M2 .. M7 A1 A2 A3 A4 M W   ← FP pipeline
F f ....             ← flushed on branch misprediction
```

### Branch penalty

Pipeline depth to branch resolution = P. If prediction is wrong, squash P−1 stages (the ones already fetched).

> **CPI = CPI_base + branch_freq × (taken_freq × taken_penalty + untaken_freq × untaken_penalty)**

**Static predict not-taken** (5-stage, MIPS resolves in ID):
- untaken: 0 penalty (guess correct).
- taken: 1 bubble (IF of fall-through squashed).

**Static predict taken** in a deeper pipeline where target is known in IF2 but condition in EX:
- taken: penalty = `stages from IF to where target is known − 1`.
- untaken: penalty = `stages from IF to where condition is known − 1`.

**Branch delay slot:** compiler fills the slot after the branch with a useful independent instruction; if none, insert NOP.

### Worked crossover (W17 final Q4a, 7-stage IF1 IF2 ID1 ID2 EX MEM WB, target in IF2, condition in EX)

- **Predicted not-taken (A):** taken → flush 4 (IF1..ID2), untaken → 0. `CPI_A = 1 + 0.2·(x·4 + (1−x)·0) = 1 + 0.8x`
- **Predicted taken (B):** taken → 1 (need IF1 for PC→target), untaken → 4. `CPI_B = 1 + 0.2·(x + 4(1−x)) = 1.8 − 0.6x`
- Equal when `1 + 0.8x = 1.8 − 0.6x` → `x = 57%`.

---

## 8. MIPS Floating-Point Pipeline

Extension of 5-stage with multi-cycle EX:

```
          ┌── A1 A2 A3 A4 ──┐   (FP add, 4 cycles, fully pipelined)
F   D ────┼── M1 M2 .. M7 ──┼── MEM   WB
          └── div (not pipelined, ~24) ──┘
```

Key rules for exam diagrams:
- Multi-cycle EX delays **when instructions finish**. Later instructions may **stall in ID** waiting for operand (RAW) or for **WB port** (structural on regfile).
- **WAW can occur** if a slow FP op writes *after* a later fast op already wrote the same register (exam often tests this). Resolved by stalling issue.
- **Structural hazard on MEM or WB**: two instructions arriving at the same cycle — older goes first, newer stalls.

### Scheduling tips for exam-style diagrams

1. Draw F,D,X,M,W columns across 30+ cycles.
2. Each inst starts F one cycle after the previous one's F (or later if IF is stalled).
3. Stall D (re-emit "s") until RAW operand available (via forwarding: end of EX or end of producing stage).
4. On MULT.D (M1..M7), following dependent add stays in ID until after M7, then proceeds.
5. Mark branch flush cells as `f`.

---

## 9. Branch Prediction

### Static schemes

- **Always not-taken** / **always taken**: simple.
- **BTFN (backward-taken, forward-not-taken)**: good for loops.
- **Profile-directed**: compiler hints based on past runs.

### Dynamic 1-bit predictor

State = last outcome. **Mispredicts twice** at loop boundaries (first and last iterations).

### Dynamic 2-bit predictor (bimodal)

Saturating counter states: **SN (00) → WN (01) → WT (10) → ST (11)**.
- Predict taken if counter ≥ 10.
- On taken, counter++; on not-taken, counter−−.
- **Mispredicts only once** at a loop exit (then recovers on next entry).

Usually indexed by low bits of PC (some bits from the branch address).

### Correlating (m, n) predictor

- m = # global history bits (BHR).
- n = # counter bits per entry.
- Table size = `2^m × 2^idx_bits × n` bits where `idx_bits` = # PC bits used.

Each (PC_index, BHR) combination has its own n-bit counter.

**Update sequence:** predict using current BHR and counter → observe outcome → update counter → shift outcome into BHR (newest on one end).

**Why it helps:** captures correlation between branches ("if the previous branch was taken, this one is usually taken").

### Worked (1,1) correlating pattern (W17 final Q4b)

BHR is 1 bit. Each PC entry has 2 counters (one per BHR=N, one per BHR=T), each a 1-bit counter (T/N).

Layout exam expects:
```
Branch  Predictor State (N,T)   BHR   Prediction   Outcome
i=2 A   T  T                     T     T            N   (BHR becomes N)
    B   T  T                     N     T            N   (BHR N)
    ...
```
Rules:
- Look up predictor[pc] under column BHR. That gives your prediction.
- Update that cell to match the outcome (1-bit).
- Shift outcome into BHR.

### Branch target buffer (BTB)

Cache of `PC → target`. Looked up in IF to provide the predicted target on the *same cycle* as the fetch. Otherwise even a correct direction prediction can't save cycles if target computation is late.

### When correlating beats local

Switch/case and if/else chains where later branches depend on earlier outcomes of the same-iteration structure. Pure local predictor can't see cross-branch patterns.

### Tournament predictor

Pit a local predictor against a global one; a meta-predictor chooses. Gives best-of-both.

---

## 10. Loop Unrolling & Scheduling

Goal: expose ILP so forwarding or OoO can hide latencies.

Process:
1. **Unroll** the loop N times (duplicate body).
2. **Rename registers** across copies so iterations don't alias (F4 → F4, F8, F12, F16, ...).
3. **Reschedule** so independent instructions fill delay slots.
4. **Adjust loop bookkeeping**: change the induction stride (`#-8` → `#-32` for unroll 4) and possibly the branch bound.
5. **Branch delay slot**: fill with the first useful instruction of next iteration.

### Classic "one iter = 8 cycles" pattern (W15 final Q4)

Given the original loop takes ~14 cycles with stalls, unroll once + rearrange: moves loads and stores to overlap FP add latency, gets 2 iterations per 16 cycles = **8 CPI/iteration**.

**Useful manoeuvres:**
- Hoist a load out of the loop that was reloading the same `sum`-style value.
- Move integer ALU ops (DADDUI, DSUBUI) to fill stall gaps.
- Put an unrelated instruction in the branch delay slot.

### Limits on unrolling speedup

- **Architectural registers** (you run out of names to rename into).
- **Reservation stations / physical registers** (OoO hardware limit).
- **ROB size** (limits in-flight window).
- **Code bloat** → I-cache pressure.
- **Loop bound not divisible** by unroll factor → need cleanup loop.

---

## 11. Dynamic Scheduling — Tomasulo (no speculation)

Goal: out-of-order execution while preserving data dependencies.

### Structures

- **Reservation Stations (RS)** per FU: hold inst, operand values (Vj, Vk), or tags (Qj, Qk) pointing to an RS that will produce the value.
- **Register status** table: for each arch register, a tag pointing to RS that will produce its next value, or "none".
- **Common Data Bus (CDB)**: broadcasts (tag, value) when an FU completes. All RSs listening for that tag latch the value.
- **Load/Store buffers**: similar to RS for memory ops; also hold computed effective addresses.

### Three stages (per instruction)

1. **Issue (IS)** — in-order. Get instruction from queue. If a matching RS is free, allocate it; fill Vj/Vk from regfile or set Qj/Qk if not ready. Update register status to point to this RS. *If no RS is free, stall issue (structural hazard).*
2. **Execute (EX)** — when both operands are ready and FU is free, begin executing. Multi-cycle ops occupy FU for their latency.
3. **Write Result (WB)** — broadcast (tag, value) on CDB. Any RS or regfile waiting on that tag updates. Free the RS. *Only one CDB write per cycle per bus (structural); older wins, newer stalls WB.*

### Hazard handling

- **RAW** — natural (wait for Qj/Qk).
- **WAR** — eliminated: RS captures operand value at issue; later write can't overwrite it.
- **WAW** — eliminated: only the *latest* producer's tag stays in the register-status table.

### Exam table format (columns)

```
Inst | Issue | Begin EX | Finish EX | Write CDB
```
- Issue: cycle in which RS allocated (in program order).
- Begin EX: first cycle operands ready AND FU free.
- Finish EX: Begin + latency − 1.
- Write CDB: cycle after Finish EX (if CDB free).

### Timing rules of thumb

- Issue happens in program order, one (or N, if superscalar) per cycle.
- Begin EX = max(earliest-ready cycle of either operand, earliest free cycle of FU).
- Loads: "Begin EX" first cycle computes address; second cycle accesses memory. Can start EX even if stored value not ready (address uses integer reg).
- WAR/WAW don't stall (the whole point).

### Structural issues to watch

- RS full → can't issue, pipeline bubble.
- CDB contention → stall one writeback.
- Only one FU? Serialize multi-cycle ops.

---

## 12. Hardware Speculation — Tomasulo + ROB

Adds a **Reorder Buffer (ROB)** so results commit *in order*, enabling precise exceptions and recovery from branch mispredictions.

### Structures added

- **ROB entry** per in-flight instruction: {type, destination, value, ready, exception?}.
- Register status now points to an **ROB entry** instead of an RS — operands read out of ROB if not yet committed.
- Stores wait in ROB to commit their write to memory.

### Four stages

1. **Issue (IS)** — get from queue, allocate RS + ROB entry; if either full, stall.
2. **Execute (EX)** — when operands ready (from ROB / RS / CDB).
3. **Write Result (WB / Write CDB)** — broadcast value + ROB id; ROB entry marked ready.
4. **Commit (CT)** — oldest ROB entry, when ready, writes to regfile (or memory for stores). Frees ROB slot. **Branch mispredict detected here** → flush all ROB entries + RSs, restart fetch.

### Exam table format

```
Inst | Issue | Begin EX | Finish EX | Write CDB | Commit
```

### Timing rules

- Everything from Tomasulo, plus:
- Commit is in program order, one per cycle (or N if superscalar commit).
- Stores do address + data as available; write memory only at commit.
- A branch with perfect prediction: Issue → Execute (1 cycle for condition/target) → WB → Commit like any other.

### Why ROB matters

- **Precise exceptions:** take exception at commit, flush the rest.
- **Speculative execution past branches:** squash on mispredict without leaking state.
- **WAW/WAR fully eliminated in architectural register file** because regfile only updates at commit, in order.

### Things that extend timing

- RS or ROB full → Issue stalls.
- CDB contention → WB stalls.
- Commit bandwidth limited to M per cycle → Commit stalls.
- Branch mispredict: squash younger, restart → big bubble.

### Hardware limits that cap speedup (exam Q)

ROB size, RS count, physical registers, CDB width, # FUs, branch predictor accuracy.

---

## 13. Superscalar & VLIW

### Superscalar

Issues N instructions per cycle dynamically. Hardware picks which N can co-issue (structural + dependence check). Needs multiple ports on regfile, multiple FUs, wider CDB, wider commit.

### VLIW (Very Long Instruction Word)

**Compiler** bundles N operations into a single wide instruction with fixed slots (e.g., `[Int, FP, Mem]`). Hardware just decodes and fires — no dynamic scheduling. Any unused slot = NOP.

### Scheduling a VLIW table (W15 final Q1e style)

Slots: Int | FP | Mem. Typical latencies: Int=1, FP add=4 (pipelined), Mem=2 (addr+access).

Strategy:
1. Start all independent loads first (Mem slot).
2. Issue FP adds when operands ready (FP slot).
3. Issue stores after FP results ready (Mem slot).
4. Fit DADDUI / BNE into Int slot at the end.

### Trade-offs (short-answer gold)

| | Superscalar (OoO) | VLIW |
|---|---|---|
| Sched | HW at runtime | Compiler at compile time |
| Code compatibility | forward-compatible | breaks if FU config changes |
| Hardware | complex (RS, ROB, rename) | simple issue |
| Handles unpredictable latencies (cache miss) | well | poorly (bubbles propagate) |

---

## 14. Multithreading: CGMT, FGMT, SMT

Different ways to use cycles that would otherwise be wasted.

| | **Coarse-grained MT** | **Fine-grained MT (FGMT)** | **Simultaneous MT (SMT)** |
|---|---|---|---|
| Switch | Only on long stall (cache miss) | Every cycle, round-robin | Any cycle, any thread fills any slot |
| HW needed | Multiple register files/PCs | Same + instant switch | Same + rename tags per thread, wide issue |
| Single-thread perf | Unchanged | Hurt (thread only runs every N cycles) | Nearly unchanged |
| Util of wide issue | Poor | Moderate | Best |

**Exam scheduling question:** given N-wide issue and instruction latencies, fill a cycle-by-cycle table.

### FGMT rule

Each cycle, issue only from one thread, rotate. 2-wide FGMT means cycle 1 from thread A (up to 2 insts), cycle 2 from thread B, cycle 3 from A, ...

A stall in thread A's instruction in cycle t doesn't affect thread B's turn in cycle t+1 — the whole point.

### SMT rule

Each cycle, pick up to N instructions from any thread combination, respecting each thread's internal dependencies. Two threads with identical independent code → almost perfect 2× utilisation.

### Hardware distinctions

- **CGMT vs FGMT:** FGMT switches *every cycle*, so needs multiple register files and zero-cost context switch.
- **FGMT vs SMT:** SMT issues from *multiple threads in the same cycle*, so needs per-thread rename, per-thread tag tracking.

---

## 15. Vector Architectures: Convoys, Chimes, Chaining

### Model (VMIPS)

- 8 vector registers × 64 elements each.
- Vector FUs: add, multiply, load/store, mask, ...
- One FU of each type.

### Key metrics

- **Vector length (VL):** number of elements, ≤ max (MVL=64).
- **Convoy:** set of vector instructions that could begin execution together (no structural or RAW conflict).
- **Chime:** time to execute one convoy ≈ VL cycles (one element per cycle per lane).
- **Total time ≈ #convoys × VL + start-up overhead.**

### Chaining

Forwarding between vector FUs: the output of one vector op feeds the next before the whole vector finishes. Allows two dependent vector ops to fit in one convoy → fewer chimes.

### Exact time with start-up

For a chained sequence of K stages with start-up `T_k` each:
> **Total = sum of start-ups on the critical path + VL × (#chimes after chaining)**

### Worked (W15 Q6, VL=64, LV_startup=12)

`LV → MULV → ADDV → SV → SV`, one L/S unit, chaining:
- Convoys (no chain): `LV | MULV/ADDV | SV | SV` → 4 convoys → 4·64 = 256 cycles.
- With chaining: `LV/MULV/ADDV | SV | SV` → 3 convoys → 3·64 = 192 cycles.
- Including start-ups: LV produces element 0 at cycle 12, last at cycle 75. First SV can start ASAP at cycle 18 (`12 + MUL_start=7`? — actually SV waits for L/S unit, starts right after last LV element produced → `12 + 64 + 64 + 64 = 203`.

### Multi-lane SIMD

More lanes = more elements per cycle.
> Time ≈ start-up + VL / #lanes.
- Speedup bounded by: memory bandwidth (must feed all lanes), and start-up (amortised only at large VL).

### Why no caches in pure vector

- Vector loads often lack locality (stride, gather-scatter).
- Many memory banks + chaining already hide latency.
- A cache would waste area and rarely pay off.

### Dependencies in loops

- **Loop-carried dependence:** iteration i+1 needs value produced in iteration i.
- **Recursion dependence:** `sum = sum + …` (reduction).
- **Removing LLP limit:** split loop into independent parts, parallel reduction trees for sums.

### Exam fix-the-loop pattern

```
for (i=0; i<n; i++) {
  sum += Y[i]*b;              // recursion dep
  W[i+1] = W[i] * Y[i+1];     // loop-carried
}
```
Split into a fully parallel loop that precomputes `Y[i]*b`, then a second loop that does the sequential parts. Parallelise reductions via tree.

---

## 16. SIMD & GPUs

### SIMD extensions (SSE/AVX/NEON)

Short fixed-width vectors in CPU regfile (128/256/512-bit). Reuse scalar pipeline. No huge bank architecture. Lower throughput than full vector machines, but cheap and compatible.

### GPU memory hierarchy

- Small L1 + L2 caches (coarse), small set of DRAM banks.
- Hides memory latency with **massive hardware multithreading** (warps).
- When a warp stalls on memory, swap in a ready warp. E.g., Fermi: 48 warp contexts per SM.

### Why GPUs ≠ vector processors

Vector machines rely on bank-parallel memory. GPUs rely on many thread contexts. Same problem (hide memory latency), different mechanism.

### Key terms

- **Warp:** 32 threads executing in lockstep (SIMT).
- **SM (Streaming Multiprocessor):** group of CUDA cores + warp schedulers.
- **Divergence:** threads in a warp take different branches → serialized.

---

## 17. Exam Formula Sheet

### Performance

```
CPU time  = IC × CPI × CT
CPI_total = CPI_base + ASCPI
ASCPI     = (accesses/inst) × (AMAT − HitTime)
(accesses/inst) = 1 + (loads+stores)/1
Speedup   = T_old / T_new
Amdahl    = 1 / ((1−F) + F/S)
```

### Cost

```
Dies/wafer = π(d/2)²/A − π·d/√(2A)
Die yield  = wafer_yield / (1 + defect_density·A)^N
Cost/die   = wafer_cost / (Dies/wafer × Die yield)
```

### Cache

```
Address: [ tag | index | offset ]
sets   = C / (W × B)
AMAT   = HT + MR × MP
Multi-level: AMAT = HT1 + MR1×(HT2 + MR2×MP2)
Global MR_L2 = MR_L1 × local_MR_L2
Split L1 blend: AMAT = frac_I·AMAT_I + frac_D·AMAT_D
```

### VIPT constraint

```
cache_size / associativity ≤ page_size
```

### Pipeline CPI with branches

```
CPI = 1 + br_freq · (p_T·pen_T + p_NT·pen_NT)
```

### Vector

```
Time ≈ #chimes × VL + start-up overhead
#chimes (with chaining) often < #chimes (without)
Multi-lane: Time ≈ startup + VL / lanes
```

---

## 18. Exam Attack Plan

**First 2 minutes:** read entire exam. Mark point values. Do cheap points first (short-answer, formula plug-ins), leave long pipeline/Tomasulo diagrams for a block of time.

**For cache / AMAT questions:**
1. Write down: C, W, B, HT, MP, MR.
2. Compute frac_I and frac_D if split L1.
3. Decide if there's a write-buffer modifier or structural hazard adjuster.
4. Plug into AMAT, then CPI, then CPU time.

**For pipeline diagrams:**
1. Draw column headers for enough cycles (30+ for FP pipelines).
2. Fill F column in-order, advancing 1 per cycle unless stall.
3. For each inst, check RAW dep → stall in D with `s`.
4. For each FP multiply / add / div, spread out the multi-cycle EX.
5. Check structural (WB/MEM) conflicts → stall newer.
6. Mark branch flushes `f`.

**For Tomasulo tables:**
1. Issue column = increments strictly in program order (respecting superscalar width).
2. For each inst, track operand readiness (Vj/Vk or Qj/Qk).
3. Begin EX = max(operands-ready cycle, FU-free cycle).
4. Finish EX = Begin + latency − 1.
5. Write CDB = Finish + 1 (watch CDB contention).
6. (Speculation) Commit in program order, one per cycle (or two).

**For branch predictor traces:**
1. Draw the table including BHR.
2. For each branch in order: look up (PC, BHR) → predict → observe outcome → update counter → shift outcome into BHR.

**For VLIW/SMT/FGMT scheduling:**
1. List instruction latencies.
2. Draw cycle rows and slot columns.
3. Schedule greedily top-to-bottom, respecting dependencies and latencies.

**For vector / chime problems:**
1. List instructions, identify FUs and chaining possibilities.
2. Form convoys (max instructions that can start together).
3. Time = #chimes × VL, then refine with start-up if asked.

**Units discipline:** always convert everything to a single unit (cycles or seconds) before combining. Write `1 cycle = X ns` at the top of your page.

**If stuck:** write down the relevant formula and the known quantities. Partial credit is huge. "I don't know" in a box gets you 25% per W26 midterm rules.

---

*That's the whole course, exam-targeted. Work through one past final under timed conditions after you read this — that's when the patterns click.*
