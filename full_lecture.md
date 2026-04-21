# ECSE 425 — Full Lecture Notes

Converted from `full lectire.pdf` (541 pages). Section headings use **actual PDF page numbers**, not the slide-labelled page numbers in PPT footers.

## Contents

- [Lecture 1](#lecture-1) — PDF pages 1–56
- [Lecture 2](#lecture-2) — PDF pages 57–139
- [Lecture 3](#lecture-3) — PDF pages 140–172
- [Lecture 4](#lecture-4) — PDF pages 173–227
- [Lecture 5](#lecture-5) — PDF pages 228–254
- [Lecture 6](#lecture-6) — PDF pages 255–274
- [Lecture 7](#lecture-7) — PDF pages 275–354
- [Lecture 8](#lecture-8) — PDF pages 355–410
- [Lecture 9](#lecture-9) — PDF pages 411–447
- [Lecture 10](#lecture-10) — PDF pages 448–512
- [Lecture 11](#lecture-11) — PDF pages 513–541

---


# Lecture 1
_PDF pages 1–56._

## PDF Page 1

```
ECSE 425 Lecture 1
   Introduction

    © Brett H. Meyer
```

![page 1 image](images/img-001-000.png)

## PDF Page 2

```
The Question in Computer Architecture
• Suppose you’re Chief Architect of the Zen
  platform at AMD
  – Zen 4, in 2022: 6.5 billion transistors, 66 mm2
  – 5 nm TSMC manufacturing process
```

![page 2 image](images/img-002-002.png)

![page 2 image](images/img-002-003.png)

## PDF Page 3

```
Source: Fritzchens Fritz
```

![page 3 image](images/img-003-004.png)

![page 3 image](images/img-003-005.png)

![page 3 image](images/img-003-006.png)

## PDF Page 4

```
The Question in Computer Architecture
• What do you do with 1.8B more transistors?
• Zen 5, in 2024: 70 mm2, 4 nm TSCM process
• Memory System                           Source: Fritzchens Fritz

   – Larger LD/ST queue
   – L1 Data Cache
       • 36 → 48 KB capacity
       • 8- → 12-way s.a.
       • 32 → 64 B/clk
   – L2 Cache
       • 8- → 16-way s.a.
       • 32 → 64 B/clk
```

![page 4 image](images/img-004-007.png)

![page 4 image](images/img-004-008.png)

![page 4 image](images/img-004-009.png)

## PDF Page 5

```
The Question in Computer Architecture
• Front-end
  – Larger branch prediction structures         Source: Fritzchens Fritz

  – 32 → 64 B/clk fetch
  – Larger L2 I-TLB
     • 512 → 2048 entries
  – Double decoder
    throughput
```

![page 5 image](images/img-005-010.png)

![page 5 image](images/img-005-011.png)

![page 5 image](images/img-005-012.png)

## PDF Page 6

```
The Question in Computer Architecture
• Back-end
  – 320 → 448 In-flight instructions
  – 192 → 240 Registers                          Source: Fritzchens Fritz

  – 4 → 6 ALUs
  – 1 → 3 Multipliers
  – 2 → 3 Branch units
  –…

Learn more
```

![page 6 image](images/img-006-013.png)

![page 6 image](images/img-006-014.png)

![page 6 image](images/img-006-015.png)

## PDF Page 7

```
The Real Question in Computer Architecture

• What do you do with more transistors …
• … and meet design goals
   – Performance
   – Cost
   – Power
   – Reliability
   –…
```

![page 7 image](images/img-007-016.png)

![page 7 image](images/img-007-017.png)

## PDF Page 8

```
Apple A19 Pro
    Special-purpose heterogeneous system-on-chip, 3 nm, 99 mm2, >20B transistors

    [Source: Apple]
```

![page 8 image](images/img-008-018.png)

![page 8 image](images/img-008-019.png)

![page 8 image](images/img-008-020.png)

## PDF Page 9

```
NVIDIA GB202
    4 nm, 754 mm2, 24,576-Core, >400B transistor parallel processing behemoth

    [Source: NVIDIA]
```

![page 9 image](images/img-009-021.png)

![page 9 image](images/img-009-022.png)

![page 9 image](images/img-009-023.png)

## PDF Page 10

```
Why is Architecture Interesting?
• Computer architecture is the heart of computer
  engineering
• Bigger, stronger, faster!
  – Semiconductor industry relies on constant improvement
    (a.k.a. Moore’s Law)
  – Architects must take growing resources and deliver!
• Clever design and organization
• Remarkable insights and algorithms
```

![page 10 image](images/img-010-024.png)

![page 10 image](images/img-010-025.png)

## PDF Page 11

```
Why is Architecture Challenging?
• Constraints conspire to make continual
  improvement difficult
   – Cost: can’t make chips bigger
   – Power: can’t make chips do more in the same time
   – Reliability: must ensure chips do things right almost
     all the time
• The effects of new features are complex
• Evaluation is complex, too!
• A good idea isn’t enough:
   – Implementable?
   – Used enough to change metrics?

                                                              [Source: IBM; Techpowerup]
```

![page 11 image](images/img-011-026.png)

![page 11 image](images/img-011-027.png)

![page 11 image](images/img-011-028.png)

![page 11 image](images/img-011-029.png)

## PDF Page 12

```
This is not ECSE 425

                                         [Source: xkcd.com]
```

![page 12 image](images/img-012-030.png)

![page 12 image](images/img-012-031.png)

![page 12 image](images/img-012-032.png)

## PDF Page 13

```
This is also not ECSE 425

                                         [Source: YouTube, @mattbatwings]
```

![page 13 image](images/img-013-033.png)

![page 13 image](images/img-013-034.png)

![page 13 image](images/img-013-035.png)

## PDF Page 14

```
ECSE 425 Also Is Not
• A system design course
  – We will cover some related concepts
  – See ECSE 421 for more of this
• A microcontroller programming course
  – We will cover some related concepts
  – See ECSE 444 for more of this
• A multiprocessor computing course
  – We will cover some related concepts
  – See ECSE 420 for more of this
```

![page 14 image](images/img-014-036.png)

![page 14 image](images/img-014-037.png)

## PDF Page 15

```
What is ECSE 425?
• An introduction to the architecture of modern, high-
  performance computers
• What is computer architecture?
   – The art and science of selecting and interconnecting hardware
     components to create a computer that satisfies application
     requirements
• What we’ll learn
   – How to organize a processor for performance
   – How other constraints (e.g., cost, power, etc.) influence computer
     design
   – How to judge the resulting trade-offs quantitatively
```

![page 15 image](images/img-015-038.png)

![page 15 image](images/img-015-039.png)

## PDF Page 16

```
Why Am I Here?
• Education
  – BS’03 EE, CS, Math: University of Wisconsin-Madison
  – MS’05 ECE: Carnegie Mellon University
  – PhD’09 ECE: Carnegie Mellon University
• Postdoctoral Researcher
  – Computer Science Department, University of Virginia
• McGill University
  – Assistant Professor, 2011-2017
  – Associate Professor, 2017-
              This is my favorite undergraduate course, and
                  was one of my favorites as a student!
```

![page 16 image](images/img-016-040.png)

![page 16 image](images/img-016-041.png)

## PDF Page 17

```
Why Am I Here?
• >20 years of research in computer architecture
  and design automation for embedded systems
  – >70 publications with ~100 different collaborators
• Related Research Areas
  – Hardware-software co-design of multiprocessors
  – Fault-tolerant and safety-critical systems
  – Embedded machine learning
  – ✨New✨ algorithmic bias and fairness
         Want to learn more? Check out rssl.ece.mcgill.ca!
```

![page 17 image](images/img-017-042.png)

![page 17 image](images/img-017-043.png)

![page 17 image](images/img-017-044.png)

![page 17 image](images/img-017-045.png)

![page 17 image](images/img-017-046.png)

![page 17 image](images/img-017-047.png)

## PDF Page 18

```
Other Passions and Things
• Other Passions
  – Music, running, video games, D&D
  – Science fiction, fantasy, …
  – Coffee, beer, and gin
• You should talk to me about
  – Marathon training
  – ML research, AI ethics
  – Why you should
    consider grad school
```

![page 18 image](images/img-018-048.png)

![page 18 image](images/img-018-049.png)

![page 18 image](images/img-018-050.png)

![page 18 image](images/img-018-051.png)

![page 18 image](images/img-018-052.png)

## PDF Page 19

```
Why Are You Here?
```

![page 19 image](images/img-019-053.png)

![page 19 image](images/img-019-054.png)

## PDF Page 20

```
It’s OK to not be OK
• If you need assistance, need to miss activities, or
  need more time for something, just ask
• You are always welcome to talk to me
• You never owe me personal information, about
  your health, mental or physical, or otherwise
• If I can’t help, I probably know someone who can
• I’ll work with you: I promise
                                                                 With thanks to
                                                                 @ProfChrisMJones

                      © 2023 Brett H. Meyer   ECSE 541, F-23, Lecture 1      20
```

![page 20 image](images/img-020-055.png)

![page 20 image](images/img-020-056.png)

## PDF Page 21

```
Course Information
• Course information is available on MyCourses
  – Course schedule
  – Lecture notes and recordings
  – Assignments and tutorials
  – Past exams
• All other communication will occur on Teams
  – Important announcements will be posted there, and
    I will assume you have read them
  – Join W26 ECSE 425 with code w4e0ymo
```

![page 21 image](images/img-021-057.png)

![page 21 image](images/img-021-058.png)

## PDF Page 22

```
Textbook
• The textbook is required:
  lecture will summarize or
  elaborate textbook content,
  but not reproduce it
• It is available in digital
  format at Le James
```

![page 22 image](images/img-022-059.png)

![page 22 image](images/img-022-060.png)

![page 22 image](images/img-022-061.png)

## PDF Page 23

```
Syllabus
• Fundamentals of Quantitative Design (Chapter 1)
• Memory Hierarchy (Appendix B)
• Pipelining (Appendix C)
• Instruction-level Parallelism (Chapter 3)
• Data-level Parallelism (Chapter 4)
```

![page 23 image](images/img-023-062.png)

![page 23 image](images/img-023-063.png)

## PDF Page 24

```
Grading
• Project        25%
• Midterm Exam   25%
• Final Exam     50%
```

![page 24 image](images/img-024-064.png)

![page 24 image](images/img-024-065.png)

## PDF Page 25

```
Project
• Made possible by EUS
• Design and implement a pipelined processor
    – Significant design in VHDL
    – Programmed in assembly
    – Simulated in ModelSim
• Work in groups of four
    – Consider early who to work with!
• Deliverables, (possibly) with well-written reports
    – Assembler
    – Pipelined design
    – Optimized design
    – Final demonstration
```

![page 25 image](images/img-025-066.png)

![page 25 image](images/img-025-067.png)

## PDF Page 26

```
Tutorials
• Tutorials are here to help you understand how to
  solve problems
  – We will release problem sets before each tutorial session
    to you a chance to solve them on your own
  – The TA will explain how to approach each problem during
    the tutorial session
• Working problems is critical to your success on the
  exams, which account for 75% of your grade
• Tutorial assignments will be be graded
```

![page 26 image](images/img-026-068.png)

![page 26 image](images/img-026-069.png)

## PDF Page 27

```
Exams
• This is not an easy course
• Take the exams seriously!
• Ask for help: there’s plenty available
                      W17 Midterm                                                          W17 Final
                                                                   8                                                               12
                                                                                                                                   10
                                                                   6
                                                                                                                                   8
                                                                   4                                                               6
                                                                                                                                   4
                                                                   2
                                                                                                                                   2
                                                                   0                                                               0
       0 5 10 15 20 25 30 35 40 45 50 55 60 65 70 75 80 85 90 95       0 5 10 15 20 25 30 35 40 45 50 55 60 65 70 75 80 85 90 95
```

![page 27 image](images/img-027-070.png)

![page 27 image](images/img-027-071.png)

## PDF Page 28

```
Exams
• Closed-book
  – I’ll give you the equations you need
• Midterm: in-class, Thursday, February 26
  – Covering the first half of the course
• Final: scheduled and run by the University
  – Cumulative!
• Past exams will be posted with solutions
  – But note that I assess student learning differently now
    than I did in 2017
```

![page 28 image](images/img-028-072.png)

![page 28 image](images/img-028-073.png)

## PDF Page 29

```
Course Policies
• Project
  – No late work …
     • … but some deadlines are more like suggestions
  – No generative AI
     • You’re here to develop expertise,
       not to learn how to delegate your cognition
  – Collaboration within defined groups only
     • We’ll be using plagiarism detection
```

![page 29 image](images/img-029-074.png)

![page 29 image](images/img-029-075.png)

## PDF Page 30

```
Course Policies
• Exams
  – Do better on the final than the midterm?
     • We’ll transfer the weight to the final
  – Know you don’t know?
     • I don’t know gets you 1/4 credit on a question
  – Meme bonus
     • Share a meme related to the course in the appropriate
       Teams channel for a bonus on the final
```

![page 30 image](images/img-030-076.png)

![page 30 image](images/img-030-077.png)

## PDF Page 31

```
How to succeed in this course
• Come to class!
   – Attendance and performance are correlated
• Keep up with the material
   – We build up ideas, concept by concept
   – Falling behind makes it harder to benefit from class
• Work together
   – You are a part of a community
   – Learning together is easier
• Get help
   – Don’t just let this semester happen to you
   – Stay proactive, ask for assistance
```

![page 31 image](images/img-031-078.png)

![page 31 image](images/img-031-079.png)

## PDF Page 32

```
Questions?
```

![page 32 image](images/img-032-080.png)

![page 32 image](images/img-032-081.png)

## PDF Page 33

```
Fundamentals of Computer Design
• Three principles
   – Make the common case fast (Amdahl’s law)
   – Exploit parallelism (at all levels)
   – Exploit locality (caches, memory hierarchy)
• How should performance be measured?
• What other factors affect an architecture?
   – Latency
   – Cost
   – Power
   – Reliability
```

![page 33 image](images/img-033-082.png)

![page 33 image](images/img-033-083.png)

## PDF Page 34

```
Memory Hierarchy
• Maintaining the illusion of fast, infinite memory
• Multiple-level memory system
• Cache performance and optimization
• Virtual memory organization

                     Copyright © 2019 Elsevier Inc. All rights reserved.

        Lots of work needed to hide memory access delay
```

![page 34 image](images/img-034-084.png)

![page 34 image](images/img-034-085.png)

![page 34 image](images/img-034-086.png)

## PDF Page 35

```
  Pipelining
  • Just like an assembly line
  • Ideally: one instruction per clock cycle

                                          Copyright © 2021 Elsevier Inc. All rights reserved.

               Reality: overheads; hazards, dependencies ⇒ stalls!
                                             © 2026 Brett
Figure 4.46 Traditional multiple-clock-cycle pipeline     H. Meyer of five instructions
                                                       diagram                       ECSE
                                                                                        in425, W-26, 4.45.
                                                                                           Figure    Lecture 1   35
```

![page 35 image](images/img-035-087.png)

![page 35 image](images/img-035-088.png)

![page 35 image](images/img-035-089.png)

## PDF Page 36

```
Instruction-Level Parallelism (ILP)
• Goal: exploit instruction independence to improve performance
• Challenge: hazards, dependencies ⇒ stalls
• Superscalar instruction execution
   – Allow more than one instruction to complete at a time
• Instruction scheduling
   – Reorder instructions to hide stalls
• Branch prediction
   – Guess which execution path to take and start fetching
• Speculative instruction execution
   – Guess, execute, and discard wrong path results
```

![page 36 image](images/img-036-090.png)

![page 36 image](images/img-036-091.png)

## PDF Page 37

```
Data-Level Parallelism
• ILP has limits; boost performance with data-level parallelism!
• Some applications do the same operation over and over on many different
  pieces of data
    – Video, 3D graphics, machine learning
• Single-instruction, multiple-data machines (SIMD)
    – Vector architectures
    – Multimedia SIMD instruction
      set extensions
    – Graphical processing units (GPUs)
                                                              [ Source: ASUS ]
```

![page 37 image](images/img-037-092.png)

![page 37 image](images/img-037-093.png)

![page 37 image](images/img-037-094.png)

## PDF Page 38

```
Computer Architecture
         History
  Intel: 1971 to 2008
```

![page 38 image](images/img-038-095.png)

![page 38 image](images/img-038-096.png)

## PDF Page 39

```
Intel Processors: Transistors
```

![page 39 image](images/img-039-097.png)

![page 39 image](images/img-039-098.png)

![page 39 image](images/img-039-099.png)

## PDF Page 40

```
Intel Processors: Frequency
```

![page 40 image](images/img-040-100.png)

![page 40 image](images/img-040-101.png)

![page 40 image](images/img-040-102.png)

## PDF Page 41

```
4004 (1971)
•   First microprocessor
    – For Busicom calculator
• Characteristics
    – 10 μm NMOS process
    – 2300 transistors
    – 400 – 800 kHz
    – 4-bit word size
    – 16-pin DIP package
• Masks hand cut from Rubylith
    – Drawn with color pencils
    – 1 metal, 1 poly
    – Diagonal lines (!)
```

![page 41 image](images/img-041-103.png)

![page 41 image](images/img-041-104.png)

![page 41 image](images/img-041-105.png)

## PDF Page 42

```
8008 (1972)
•   8-bit follow-on
    – Dumb terminals
• Characteristics
    – 10 μm NMOS process
    – 3500 transistors
    – 500 – 800 kHz
    – 8-bit word size
    – 18-pin DIP package
    – 14-bit address bus
    – 16 KB of memory
• Note 8-bit datapaths
    – Individual transistors visible
```

![page 42 image](images/img-042-106.png)

![page 42 image](images/img-042-107.png)

![page 42 image](images/img-042-108.png)

## PDF Page 43

```
8080 (1974)
• 16-bit address bus
  – Used in Altair computer
• Characteristics
  – 6 μm NMOS process
  – 4500 transistors
  – 2 MHz
  – 8-bit word size
  – 40-pin DIP package
  – 64 KB of memory!
```

![page 43 image](images/img-043-109.png)

![page 43 image](images/img-043-110.png)

![page 43 image](images/img-043-111.png)

## PDF Page 44

```
8086 / 8088 (1978-9)
• 16-bit processor
   – IBM PC and PC XT
   – Introduced x86 ISA
• Characteristics
   – 3 μm NMOS process
   – 29k transistors
   – 5 – 10 MHz
   – 16-bit word size
   – 40-pin DIP package
   – 20-bit address bus (20 MB)
• Microcode ROM
```

![page 44 image](images/img-044-112.png)

![page 44 image](images/img-044-113.png)

![page 44 image](images/img-044-114.png)

## PDF Page 45

```
80286 (1982)
• Virtual memory
   – IBM PC AT
• Characteristics
   – 1.5 μm process
   – 134k transistors
   – 6-12 MHz
   – 16-bit word size
   – 68-pin PGA
• Regular datapaths, memory structures
• Bitslices clearly visible
```

![page 45 image](images/img-045-115.png)

![page 45 image](images/img-045-116.png)

![page 45 image](images/img-045-117.png)

## PDF Page 46

```
80386 (1985)
• 32-bit processor
   – Modern x86 ISA
• Characteristics
   – 1.5-1 μm process
   – 275k transistors
   – 12-40 MHz
   – 32-bit word size
   – 100-pin PGA
• 32-bit datapath,
  microcode ROM,
  synthesized control
```

![page 46 image](images/img-046-118.png)

![page 46 image](images/img-046-119.png)

![page 46 image](images/img-046-120.png)

## PDF Page 47

```
80486 (1989)
•   Pipelining
    – Five stages: F, D, E, M, W
    – Floating point unit
    – 8 KB cache
• Characteristics
    – 1-0.6 μm process
    – 1.2M transistors
    – 25-100 MHz
    – 32-bit word size
    – 168-pin PGA
• On-chip cache, integer datapath,
  microcode, synthesized control
```

![page 47 image](images/img-047-121.png)

![page 47 image](images/img-047-122.png)

![page 47 image](images/img-047-123.png)

![page 47 image](images/img-047-124.png)

![page 47 image](images/img-047-125.png)

![page 47 image](images/img-047-126.png)

![page 47 image](images/img-047-127.png)

![page 47 image](images/img-047-128.png)

![page 47 image](images/img-047-129.png)

![page 47 image](images/img-047-130.png)

![page 47 image](images/img-047-131.png)

## PDF Page 48

```
Pentium (1993)
•   Superscalar
     –   Two instructions per cycle
     –   5-stage integer pipeline
     –   Pipelined floating point unit
     –   Separate 8 KB I$ & D$
•   Characteristics
     –   0.8-0.35 μm process
     –   3.2M transistors
     –   60-300 MHz
     –   8-16 W
     –   32-bit word size
     –   296-pin PGA
     –   64-bit data bus
•   Caches, datapath, control logic
•   Bugs! FDIV, F00F
•   Heat a problem for 5V chips
```

![page 48 image](images/img-048-132.png)

![page 48 image](images/img-048-133.png)

![page 48 image](images/img-048-134.png)

## PDF Page 49

```
Pentium Pro / II / III (1995-9)
•   Dynamic execution (1995-9)
     –   3 micro-ops / cycle
     –   Out-of-order execution
     –   16-32 KB I$ & D$
     –   Multimedia instructions
     –   PIII adds 256+ KB L2$
•   Characteristics
     –   0.6-0.18 μm process
     –   5.5M-28M transistors
     –   166-1000 MHz
     –   Up to 43 W
     –   32-bit word size
     –   MCM / SECC
     –   36-bit address bus (64 GB)
```

![page 49 image](images/img-049-135.png)

![page 49 image](images/img-049-136.png)

![page 49 image](images/img-049-137.png)

## PDF Page 50

```
Pentium 4 (2001)
•   Deep pipeline
     – 20 stages!
     – Very fast clock
     – 256-1024 KB L2$
•   Characteristics
     – 180 – 65 nm process
     – 42-125M transistors
     – 1.4-3.4 GHz
     – Up to 160 W
     – 32/64-bit word size
     – 478-pin PGA
•   Units start to become invisible on
    this scale
```

![page 50 image](images/img-050-138.png)

![page 50 image](images/img-050-139.png)

![page 50 image](images/img-050-140.png)

## PDF Page 51

```
Pentium M (2003)
• Pentium III derivative
   – Better power efficiency
   – 1-2 MB L2$
• Characteristics
   – 130 – 90 nm process
   – 140M transistors
   – 0.9-2.3 GHz
   – 6-25 W
   – 32-bit word size
   – 479-pin FCBGA
• Cache dominates chip area
```

![page 51 image](images/img-051-141.png)

![page 51 image](images/img-051-142.png)

![page 51 image](images/img-051-143.png)

## PDF Page 52

```
Core 2 Duo (2006)
•   Dual core
    – 64-bit processor
    – 1-2 MB L2$ / core
• Characteristics
    – 65-45 nm process
    – 291M transistors
    – 1.6-3+ GHz
    – 65 W
    – 32/64 bit word size
    – 775 pin LGA
• Much better performance/power
```

![page 52 image](images/img-052-144.png)

![page 52 image](images/img-052-145.png)

![page 52 image](images/img-052-146.png)

## PDF Page 53

```
Core i7 (2008)
• Quad core (& more)
   – Refinement of Core architecture
   – 2 MB L3$ / core
• Characteristics
   – 45-32 nm process
   – 731M transistors
   – 2.66-3.33+ GHz
   – Up to 130 W
   – 32/64 bit word size
   – 1366-pin LGA
   – Multithreading
• On-die memory controller
```

![page 53 image](images/img-053-147.png)

![page 53 image](images/img-053-148.png)

![page 53 image](images/img-053-149.png)

## PDF Page 54

```
Atom (2008)
• Low power CPU for netbooks
   – Pentium-style architecture
   – 512KB+ L2$
• Characteristics
   – 45-32 nm process
   – 47M transistors
   – 0.8-1.8+ GHz
   – 1.4-13 W
   – 32/64-bit word size
   – 441-pin FCBGA
• Low voltage (0.7 – 1.1 V) operation
   – Excellent performance/power
```

![page 54 image](images/img-054-150.png)

![page 54 image](images/img-054-151.png)

![page 54 image](images/img-054-152.png)

## PDF Page 55

```
Summary
• Over four decades
   – 105 increase in transistor count
   – 104 increase in clock frequency
```

![page 55 image](images/img-055-153.png)

![page 55 image](images/img-055-154.png)

![page 55 image](images/img-055-155.png)

## PDF Page 56

```
Next Time
• Fundamentals of Computer Design
  – Read Chapter 1!
```

![page 56 image](images/img-056-156.png)

![page 56 image](images/img-056-157.png)


# Lecture 2
_PDF pages 57–139._

## PDF Page 57

```
      ECSE 425 Lecture 2
Trends in Computer Architecture
     H&P Chapter 1, Appendix A

            © Brett H. Meyer
```

![page 57 image](images/img-057-158.png)

## PDF Page 58

```
This Time
• Metrics and constraints
• Classes of computers
• Parallelism
• What is computer architecture anyway?
  – Featuring RISC-V
• Trends!
```

![page 58 image](images/img-058-160.png)

![page 58 image](images/img-058-161.png)

## PDF Page 59

```
Trends in Single Processor Performance

 This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)
                                                                                                                                                                                                                                       Intel Xeon E-2388G 8 cores (2 threads/core) 3.2 GHz (Boost to 5.1 GHz)
© Elsevier 2025                                                                                                                                                                                                                      Intel Xeon E-2378G 8 cores (2 threads/core) 2.8 GHz (Boost to 5.1 GHz)
                                                                                                                                                                                                                                  Intel Xeon E-2278G 8 cores (2 threads/core) 3.8 GHz (Boost to 5.0 GHz)
                                                                                                                                                                                                                                                 Intel Xeon E-2278G 8 cores 3.8 GHz (Boost to 5.0 GHz)
                                                                                                                                                                                                                          Intel Xeon E-2186G 6 cores (2 threads / core) 3.8 GHz (Boost to 4.7 GHz)
                                                                                                                                                                                                                                          Intel Xeon Gold 6146 12 cores 3.2 GHz (Boost to 4.2 GHz)
                                                                                                                                                                                                                                                    Intel Core i7 4 cores 4.2 GHz (Boost to 4.5 GHz)
                                                                                                                                                                                                                                                    Intel Core i7 4 cores 4.0 GHz (Boost to 4.2 GHz)
                                                                                                                                                                                                                                               Intel Core i7 4 cores 4.0 GHz (Boost to 4.2 GHz)
                                                                                                                                                                                                                                             Intel Xeon 4 cores 3.7 GHz (Boost to 4.1 GHz)
                                                                                             100,000                                                                                                                                  Intel Xeon 4 cores 3.6 GHz (Boost to 4.0 GHz)
                                                                                                                                                                                                                                    Intel Xeon 4 cores 3.6 GHz (Boost to 4.0 GHz)                                                   88,833
                                                                                                                                                                                                                              Intel Core i7 4 cores 3.4 GHz (boost to 3.8 GHz)                                        73,748
                                                                                                                                                                                                                           Intel Xeon 6 cores, 3.3 GHz (boost to 3.6 GHz)                                       59,781        87,716
                                                                                                                                                                                                                     Intel Xeon 4 cores, 3.3 GHz (boost to 3.6 GHz)                                 49,870
                                                                                                                                                                                                   Intel Core i7 Extreme 4 cores 3.2 GHz (boost to 3.5 GHz)                              39,419                        69,279
                                                                                                                                                                                                                                                                               31,999                           53,612
                                                                                                                                                                                                               Intel Core Duo Extreme 2 cores, 3.0 GHz                21,871                             49,935
                                                                                                                                                                                                                                                                                                 40,967
                                                                                                                                                                                                         Intel Core 2 Extreme 2 cores, 2.9 GHz                                         34,967
                                                                                                                                                                                                                                                                              24,129
                                                                                              10,000                                                                                                                 AMD Athlon 64, 2.8 GHz
                                                                                                                                                                                                                  AMD Athlon, 2.6 GHz                        14,387 19,484

                                                              Performance (vs. VAX-11/780)
                                                                                                                                                                                                          Intel Xeon EE 3.2 GHz                      11,865        
                                                                                                                                                                                                                                                            
                                                                                                                                                                                                                                           6,681 7,108  
                                                                                                                           Intel D850EMVR motherboard (3.06 GHz, Pentium 4 processor with Hyper-Threading Technology)                6,043
                                                                                                                                                                                                                                          
                                                                                                                                                                                               IBM Power4, 1.3 GHz               4,195
                                                                                                                                                                                                                             3,016
                                                                                                                                                         Intel VC820 motherboard, 1.0 GHz Pentium III processor
                                                                                                                                                                                                                        1,779
                                                                                                                                                        Professional Workstation XP1000, 667 MHz 21264A
                                                                                                                                                      Digital AlphaServer 8400 6/575, 575 MHz 21264               1,267
                                                                                               1000                                                                                                          993
                                                                                                                                                        AlphaServer 4000 5/600, 600 MHz 21164
                                                                                                                                                                                                      649
                                                                                                                                                         Digital Alphastation 5/500, 500 MHz
                                                                                                                                                                                                  481
                                                                                                                                                   Digital Alphastation 5/300, 300 MHz
                                                                                                                                                                                            280                                                     23%/year                         12%/year                 9%/year
                                                                                                                                             Digital Alphastation 4/266, 266 MHz
                                                                                                                                                                                        183
                                                                                                                                          IBM POWERstation 100, 150 MHz             117
                                                                                                100                                       Digital 3000 AXP/500, 150 MHz
                                                                                                                                                                              80
                                                                                                                                              HP 9000/750, 66 MHz
                                                                                                                                                                        51

                                                                                                                                     IBM RS6000/540, 30 MHz        24              52%/year
                                                                                                                                    MIPS M2000, 25 MHz
                                                                                                                                                          18
                                                                                                                              MIPS M/120, 16.7 MHz
                                                                                                                                                       13
                                                                                                 10                         Sun-4/260, 16.7 MHz   9
                                                                                                                          VAX 8700, 22 MHz
                                                                                                                                               5
                                                                                                       AX-11/780, 5 MHz

                                                                                                            25%/year
                                                                                                  1 1
                                                                                                  1978 1980 1982 1984 1986 1988 1990 1992 1994 1996 1998 2000 2002 2004 2006 2008 2010 2012 2014 2016 2018 2020 2022
                                                                                                                                                                                         
                                                               Figure 1.1 Growth in processor performance over 45 years.This
                                                                                                                       
                                                                                                                                  © chart
                                                                                                                                      2026 plots
                                                                                                                                             Brett
                                                                                                                                                 H.   Meyer
                                                                                                                                                  program  performance relative to the VAX ECSE
                                                                                                                                                                                
                                                                                                                                                                                                   425,
                                                                                                                                                                                            11/780 as
                                                                                                                                                                                                   
                                                                                                                                                                                                         W-26, by
                                                                                                                                                                                                       measured  Lecture     2
                                                                                                                                                                                                                     the SPEC
                                                                                                                                                                                                                                                                                                                                              3
                                                                                                                                                                                                                           
                                                               integer base benchmarks (see Section 1.8).Prior to the mid-1980s,growth in processor performance was largely technology driven and averaged about
                                                                                                                                                                                                               
                                                               25% per year,or doubling performance every 3.5 years.The increase in growth to about 52% starting in 1986,or doubling every 2 years,is attributable to
```

![page 59 image](images/img-059-162.png)

![page 59 image](images/img-059-163.png)

## PDF Page 60

```
What made this improvement possible?

                                               This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)
• Welcome to the eras tour!
• Prior to the mid 1980s, IC manufacturing                                                                                                 100,000

  technology drove early this improvement                                                                                                   10,000

                                                                                                            Performance (vs. VAX-11/780)
                                                                                                                                                                         Intel D850EMVR motherboard

                                                                                                                                                                                                     D
                                                                                                                                             1000

                                                                                                                                                                                                  Dig
                                                                                                                                                                                             Digital A
                                                                                                                                                                                           IBM POWER
                                                                                                                                              100                                      Digital 3000 A
                                                                                                                                                                                            HP 9000/7

                                                                                                                                                                                  IBM RS6000/540, 3
                                                                                                                                                                                 MIPS M2000, 25 MH
                                                                                                                                                                             MIPS M/120, 16.7 MHz
                                                                                                                                               10                         Sun-4/260, 16.7 MHz    9
                                                                                                                                                                        VAX 8700, 22 MHz
                                                                                                                                                                                             5
                                                                                                                                                     AX-11/780, 5 MHz

                                                                                                                                                          25%/year
                                                                                                                                                1 1
                                                                                                                                                1978 1980 1982 1984 1986 198
                                                                                                                                                                   
                       © 2026 Brett H. Meyer   ECSEFigure
                                                    425, 1.1
                                                          W-26,        processor4performanc
                                                                 Lecture
                                                              Growth in 2
                                                                   
                                                                                                             integer base benchmarks (see Section 1.8).P
                                                                                                                                                    
                                                                                                             25% per year,or doubling performance every
```

![page 60 image](images/img-060-164.png)

![page 60 image](images/img-060-165.png)

## PDF Page 61

```
What made this improvement possible?

                               This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)
                                                                                                                                                                                                                                                                     Intel Xeon E
                                                                                                                                                                                                                                                                   Intel Xeon E-2

• The RISC era begins!
                                                                                                                                                                                                                                                                Intel Xeon E-227
                                                                                                                                                                                                                                                                               Inte
                                                                                                                                                                                                                                                        Intel Xeon E-2186G 6 c
                                                                                                                                                                                                                                                                        Intel Xeon
                                                                                                                                                                                                                                                                                  I
                                                                                                                                                                                                                                                                                  I
                                                                                                                                                                                                                                                                             Intel

• The single-threaded RISC era is
                                                                                                                                                                                                                                                                           Intel X
                                                                                                                           100,000                                                                                                                                  Intel Xeon 4
                                                                                                                                                                                                                                                                  Intel Xeon 4 co
                                                                                                                                                                                                                                                            Intel Core i7 4 cores
                                                                                                                                                                                                                                                         Intel Xeon 6 cores, 3.3

  characterized by:
                                                                                                                                                                                                                                                   Intel Xeon 4 cores, 3.3 GHz
                                                                                                                                                                                                                                 Intel Core i7 Extreme 4 cores 3.2 GHz (boo
                                                                                                                                                                                                                                             Intel Core Duo Extreme 2 cores,
                                                                                                                                                                                                                                       Intel Core 2 Extreme 2 cores, 2.9 GH
                                                                                                                            10,000                                                                                                                 AMD Athlon 64, 2.8 GHz
                                                                                                                                                                                                                                                AMD Athlon, 2.6 GHz

                                                                                            Performance (vs. VAX-11/780)
                                                                                                                                                                                                                                        Intel Xeon EE 3.2 GHz           

   – Process technology
                                                                                                                                                                                                                                                                         6,681 7,
                                                                                                                                                         Intel D850EMVR motherboard (3.06 GHz, Pentium 4 processor with Hyper-Threading Technology)                6,043
                                                                                                                                                                                                                                                                        
                                                                                                                                                                                                                             IBM Power4, 1.3 GHz               4,195
                                                                                                                                                                                                                                                           3,016
                                                                                                                                                                                       Intel VC820 motherboard, 1.0 GHz Pentium III processor
                                                                                                                                                                                                                                                      1,779

     (fabrication of transistors)
                                                                                                                                                                                      Professional Workstation XP1000, 667 MHz 21264A
                                                                                                                                                                                    Digital AlphaServer 8400 6/575, 575 MHz 21264               1,267
                                                                                                                             1000                                                                                                          993
                                                                                                                                                                                      AlphaServer 4000 5/600, 600 MHz 21164
                                                                                                                                                                                                                                    649
                                                                                                                                                                                       Digital Alphastation 5/500, 500 MHz
                                                                                                                                                                                                                                481

   – Computer architecture
                                                                                                                                                                                 Digital Alphastation 5/300, 300 MHz
                                                                                                                                                                                                                          280                                                     2
                                                                                                                                                                           Digital Alphastation 4/266, 266 MHz
                                                                                                                                                                                                                      183
                                                                                                                                                                        IBM POWERstation 100, 150 MHz             117
                                                                                                                              100

     (use of transistors)
                                                                                                                                                                         Digital 3000 AXP/500, 150 MHz
                                                                                                                                                                                                              80
                                                                                                                                                                             HP 9000/750, 66 MHz
                                                                                                                                                                                                        51

                                                                                                                                                                   IBM RS6000/540, 30 MHz          24              52%/year

   – Compilers
                                                                                                                                                                  MIPS M2000, 25 MHz
                                                                                                                                                                                        18
                                                                                                                                                            MIPS M/120, 16.7 MHz
                                                                                                                                                                                     13
                                                                                                                               10                         Sun-4/260, 16.7 MHz   9

     (alignment of SW with HW)
                                                                                                                                                        VAX 8700, 22 MHz
                                                                                                                                                                              5
                                                                                                                                     AX-11/780, 5 MHz

                                                                                                                                          25%/year
                                                                                                                                1 1
                                                                                                                                1978 1980 1982 1984 1986 1988 1990 1992 1994 1996 1998 2000 2002 2004
                                                                                                                                                                                       
                            © 2026 Figure
                                   Brett H.
                                          1.1 Meyer                            ECSE
                                              Growth in processor performance over
                                                                             
                                                                                     425,
                                                                                   45
                                                                                     
                                                                                           W-26,
                                                                                       years.       Lecture
                                                                                                        plots 2
                                                                                            This chart              5 performan
                                                                                                                program
                                                                                                                                                                                   performan
                                                                                             integer base benchmarks (see Section 1.8).Prior to the mid-1980s,growth in processor
                                                                                                                                                                                       
                                                                                                                                                                        
                                                                                             25% per year,or doubling performance every 3.5 years.The increase in growth to about 52% start
```

![page 61 image](images/img-061-166.png)

![page 61 image](images/img-061-167.png)

## PDF Page 62

```
What made this improvement possible?

                               This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)
                                                                                                                                                                                                                                                                     Intel Xeon E
                                                                                                                                                                                                                                                                   Intel Xeon E-2

• Ever faster RISC processors keep busy
                                                                                                                                                                                                                                                                Intel Xeon E-227
                                                                                                                                                                                                                                                                               Inte
                                                                                                                                                                                                                                                        Intel Xeon E-2186G 6 c
                                                                                                                                                                                                                                                                        Intel Xeon
                                                                                                                                                                                                                                                                                  I
                                                                                                                                                                                                                                                                                  I

  by exploiting
                                                                                                                                                                                                                                                                             Intel
                                                                                                                                                                                                                                                                           Intel X
                                                                                                                           100,000                                                                                                                                  Intel Xeon 4
                                                                                                                                                                                                                                                                  Intel Xeon 4 co
                                                                                                                                                                                                                                                            Intel Core i7 4 cores
                                                                                                                                                                                                                                                         Intel Xeon 6 cores, 3.3

   – Simple instructions
                                                                                                                                                                                                                                                   Intel Xeon 4 cores, 3.3 GHz
                                                                                                                                                                                                                                 Intel Core i7 Extreme 4 cores 3.2 GHz (boo
                                                                                                                                                                                                                                             Intel Core Duo Extreme 2 cores,
                                                                                                                                                                                                                                       Intel Core 2 Extreme 2 cores, 2.9 GH
                                                                                                                            10,000                                                                                                                 AMD Athlon 64, 2.8 GHz
                                                                                                                                                                                                                                                AMD Athlon, 2.6 GHz

   – Instruction-level parallelism

                                                                                            Performance (vs. VAX-11/780)
                                                                                                                                                                                                                                        Intel Xeon EE 3.2 GHz           
                                                                                                                                                                                                                                                                         6,681 7,
                                                                                                                                                         Intel D850EMVR motherboard (3.06 GHz, Pentium 4 processor with Hyper-Threading Technology)                6,043
                                                                                                                                                                                                                                                                        
                                                                                                                                                                                                                             IBM Power4, 1.3 GHz               4,195
                                                                                                                                                                                                                                                           3,016
                                                                                                                                                                                       Intel VC820 motherboard, 1.0 GHz Pentium III processor
                                                                                                                                                                                                                                                      1,779

   – Multi-level cache hierarchy
                                                                                                                                                                                      Professional Workstation XP1000, 667 MHz 21264A
                                                                                                                                                                                    Digital AlphaServer 8400 6/575, 575 MHz 21264               1,267
                                                                                                                             1000                                                                                                          993
                                                                                                                                                                                      AlphaServer 4000 5/600, 600 MHz 21164
                                                                                                                                                                                                                                    649
                                                                                                                                                                                       Digital Alphastation 5/500, 500 MHz
                                                                                                                                                                                                                                481

• Don’t wait for branches to resolve, or
                                                                                                                                                                                 Digital Alphastation 5/300, 300 MHz
                                                                                                                                                                                                                          280                                                     2
                                                                                                                                                                           Digital Alphastation 4/266, 266 MHz
                                                                                                                                                                                                                      183
                                                                                                                                                                        IBM POWERstation 100, 150 MHz             117
                                                                                                                              100                                        Digital 3000 AXP/500, 150 MHz

  for memory accesses to complete!
                                                                                                                                                                                                              80
                                                                                                                                                                             HP 9000/750, 66 MHz
                                                                                                                                                                                                        51

                                                                                                                                                                   IBM RS6000/540, 30 MHz          24              52%/year
                                                                                                                                                                  MIPS M2000, 25 MHz
                                                                                                                                                                                        18
                                                                                                                                                            MIPS M/120, 16.7 MHz
                                                                                                                                                                                     13
                                                                                                                               10                         Sun-4/260, 16.7 MHz   9
                                                                                                                                                        VAX 8700, 22 MHz
                                                                                                                                                                              5
                                                                                                                                     AX-11/780, 5 MHz

                                                                                                                                          25%/year
                                                                                                                                1 1
                                                                                                                                1978 1980 1982 1984 1986 1988 1990 1992 1994 1996 1998 2000 2002 2004
                                                                                                                                                                                       
                            © 2026 Figure
                                   Brett H.
                                          1.1 Meyer                            ECSE
                                              Growth in processor performance over
                                                                             
                                                                                     425,
                                                                                   45
                                                                                     
                                                                                           W-26,
                                                                                       years.       Lecture
                                                                                                        plots 2
                                                                                            This chart              6 performan
                                                                                                                program
                                                                                                                                                                                   performan
                                                                                             integer base benchmarks (see Section 1.8).Prior to the mid-1980s,growth in processor
                                                                                                                                                                                       
                                                                                                                                                                        
                                                                                             25% per year,or doubling performance every 3.5 years.The increase in growth to about 52% start
```

![page 62 image](images/img-062-168.png)

![page 62 image](images/img-062-169.png)

## PDF Page 63

```
What happened in 2003?

                       This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)
                                                                                                                                                                                                                                                             Intel Xeon E-2388G 8 cores (2 threads/core) 3.2 GH

• The multi-core era begins!
                                                                                                                                                                                                                                                           Intel Xeon E-2378G 8 cores (2 threads/core) 2.8 GHz
                                                                                                                                                                                                                                                        Intel Xeon E-2278G 8 cores (2 threads/core) 3.8 GHz (Bo
                                                                                                                                                                                                                                                                       Intel Xeon E-2278G 8 cores 3.8 GHz (Boost
                                                                                                                                                                                                                                                Intel Xeon E-2186G 6 cores (2 threads / core) 3.8 GHz (Boost to
                                                                                                                                                                                                                                                                Intel Xeon Gold 6146 12 cores 3.2 GHz (Boost to
                                                                                                                                                                                                                                                                          Intel Core i7 4 cores 4.2 GHz (Boost to 4.

• IC technology improvement relied on Dennard scaling
                                                                                                                                                                                                                                                                          Intel Core i7 4 cores 4.0 GHz (Boost to 4.
                                                                                                                                                                                                                                                                     Intel Core i7 4 cores 4.0 GHz (Boost to 4.2 GH
                                                                                                                                                                                                                                                                   Intel Xeon 4 cores 3.7 GHz (Boost to 4.1 GHz)
                                                                                                                   100,000                                                                                                                                  Intel Xeon 4 cores 3.6 GHz (Boost to 4.0 GHz)
                                                                                                                                                                                                                                                          Intel Xeon 4 cores 3.6 GHz (Boost to 4.0 GHz)

   – Or constant electric field scaling:
                                                                                                                                                                                                                                                    Intel Core i7 4 cores 3.4 GHz (boost to 3.8 GHz)
                                                                                                                                                                                                                                                 Intel Xeon 6 cores, 3.3 GHz (boost to 3.6 GHz)
                                                                                                                                                                                                                                           Intel Xeon 4 cores, 3.3 GHz (boost to 3.6 GHz)
                                                                                                                                                                                                                         Intel Core i7 Extreme 4 cores 3.2 GHz (boost to 3.5 GHz)                              39,4
                                                                                                                                                                                                                                                                                                     31,999

   – When we could multiply       transistor density by 2,
                                                                                                                                                                                                                                     Intel Core Duo Extreme 2 cores, 3.0 GHz                21,871
                                                                                                                                                                                                                               Intel Core 2 Extreme 2 cores, 2.9 GHz                                         34,967
                                                                                                                                                                                                                                                                                                    24,129
                             10,000                                                                                                                                                                                                        AMD Athlon 64, 2.8 GHz
                                                                                                                                                                                                                                        AMD Athlon, 2.6 GHz                        14,387 19,484

                                                                                    Performance (vs. VAX-11/780)
     and divide per transistor power by 2, we were fine
                                                                                                                                                                                                                                Intel Xeon EE 3.2 GHz                      11,865        
                                                                                                                                                                                                                                                                                  
                                                                                                                                                                                                                                                                 6,681 7,108  
                                                                                                                                                 Intel D850EMVR motherboard (3.06 GHz, Pentium 4 processor with Hyper-Threading Technology)                6,043
                                                                                                                                                                                                                                                                
                                                                                                                                                                                                                     IBM Power4, 1.3 GHz               4,195
                                                                                                                                                                                                                                                   3,016

   – That stopped working when        VDD scaling slowed!
                                                                                                                                                                               Intel VC820 motherboard, 1.0 GHz Pentium III processor
                                                                                                                                                                                                                                              1,779
                                                                                                                                                                              Professional Workstation XP1000, 667 MHz 21264A
                                                                                                                                                                            Digital AlphaServer 8400 6/575, 575 MHz 21264               1,267
                              1000                                                                                                                                                                                                 993

• Now power consumption limits performance
                                                                                                                                                                              AlphaServer 4000 5/600, 600 MHz 21164
                                                                                                                                                                                                                            649
                                                                                                                                                                               Digital Alphastation 5/500, 500 MHz
                                                                                                                                                                                                                        481
                                                                                                                                                                         Digital Alphastation 5/300, 300 MHz
                                                                                                                                                                                                                  280                                                     23%/year                         12%/y
                                                                                                                                                                   Digital Alphastation 4/266, 266 MHz

   – Higher power density 100
                          requires greater cooling
                                                                                                                                                                                                              183
                                                                                                                                                                IBM POWERstation 100, 150 MHz             117
                                                                                                                                                                 Digital 3000 AXP/500, 150 MHz
                                                                                                                                                                                                      80
                                                                                                                                                                     HP 9000/750, 66 MHz

   – Higher temperatures cause reliability issues       52%/year                                                                                           IBM RS6000/540, 30 MHz
                                                                                                                                                          MIPS M2000, 25 MHz
                                                                                                                                                                                           24
                                                                                                                                                                                                51

                                                                                                                                                                                18

   – We can keep adding more10 transistors, but can’t power them
                                                                                                                                                    MIPS M/120, 16.7 MHz
                                                                                                                                                                             13
                                                                                                                                                  Sun-4/260, 16.7 MHz   9

     all like we used to
                                                                                                                                                VAX 8700, 22 MHz
                                                                                                                                                                      5
                                                                                                                             AX-11/780, 5 MHz

                                                                                                                                  25%/year
                                                                                                                        1 1
                                                                                                                        1978 1980 1982 1984 1986 1988 1990 1992 1994 1996 1998 2000 2002 2004 2006 2008 2010 2012
                                                                                                                                                                                               
                                                                                                     © in
                                                                                     Figure 1.1 Growth
                                                                                           
                                                                                                         2026  Brett H.
                                                                                                             processor  Meyer
                                                                                                                        performance over 45 years.This chartECSE
                                                                                                                                               
                                                                                                                                                                 plots 425, W-26,
                                                                                                                                                                       program        Lecture
                                                                                                                                                                                 performance
                                                                                                                                                                                           
                                                                                                                                                                                             relative to7the VAX 11
                                                                                                                                                                                               2       
                                                                                                                                                                           
                                                                                     integer base benchmarks (see Section 1.8).Prior to the mid-1980s,growth in processor performance was largely technolo
                                                                                                                                                                                       
                                                                                     25% per year,or doubling performance every 3.5 years.The increase in growth to about 52% starting in 1986,or doubling
```

![page 63 image](images/img-063-170.png)

![page 63 image](images/img-063-171.png)

## PDF Page 64

```
What made this improvement possible?

    This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)
                                                                                                                                                                                                                                          Intel Xeon E-2388G 8 cores (2 threads/core) 3.2 GHz (Boost to 5.1 GHz)
                                                                                                                                                                                                                                        Intel Xeon E-2378G 8 cores (2 threads/core) 2.8 GHz (Boost to 5.1 GHz)

• The turbo-boost era begins!
                                                                                                                                                                                                                                     Intel Xeon E-2278G 8 cores (2 threads/core) 3.8 GHz (Boost to 5.0 GHz)
                                                                                                                                                                                                                                                    Intel Xeon E-2278G 8 cores 3.8 GHz (Boost to 5.0 GHz)
                                                                                                                                                                                                                             Intel Xeon E-2186G 6 cores (2 threads / core) 3.8 GHz (Boost to 4.7 GHz)
                                                                                                                                                                                                                                             Intel Xeon Gold 6146 12 cores 3.2 GHz (Boost to 4.2 GHz)
                                                                                                                                                                                                                                                       Intel Core i7 4 cores 4.2 GHz (Boost to 4.5 GHz)
                                                                                                                                                                                                                                                       Intel Core i7 4 cores 4.0 GHz (Boost to 4.2 GHz)
                                                                                                                                                                                                                                                  Intel Core i7 4 cores 4.0 GHz (Boost to 4.2 GHz)

• It is difficult to expose more instruction-
                                                                                                                                                                                                                                                Intel Xeon 4 cores 3.7 GHz (Boost to 4.1 GHz)
                                                                                                100,000                                                                                                                                  Intel Xeon 4 cores 3.6 GHz (Boost to 4.0 GHz)
                                                                                                                                                                                                                                       Intel Xeon 4 cores 3.6 GHz (Boost to 4.0 GHz)                                                   88,833
                                                                                                                                                                                                                                 Intel Core i7 4 cores 3.4 GHz (boost to 3.8 GHz)                                        73,748
                                                                                                                                                                                                                              Intel Xeon 6 cores, 3.3 GHz (boost to 3.6 GHz)                                       59,781        87,716
                                                                                                                                                                                                                                                                                                       49,870

  level parallelism (ILP)
                                                                                                                                                                                                                        Intel Xeon 4 cores, 3.3 GHz (boost to 3.6 GHz)
                                                                                                                                                                                                      Intel Core i7 Extreme 4 cores 3.2 GHz (boost to 3.5 GHz)                              39,419                        69,279
                                                                                                                                                                                                                                                                                  31,999                           53,612
                                                                                                                                                                                                                  Intel Core Duo Extreme 2 cores, 3.0 GHz                21,871                             49,935
                                                                                                                                                                                                                                                                                                    40,967
                                                                                                                                                                                                            Intel Core 2 Extreme 2 cores, 2.9 GHz                                         34,967
                                                                                                                                                                                                                                                                                 24,129
                                                                                                 10,000                                                                                                                 AMD Athlon 64, 2.8 GHz
                                                                                                                                                                                                                     AMD Athlon, 2.6 GHz                        14,387 19,484

                                                                 Performance (vs. VAX-11/780)
                                                                                                                                                                                                             Intel Xeon EE 3.2 GHz                      11,865        
                                                                                                                                                                                                                                                               

• Single-processor performance improves
                                                                                                                                                                                                                                              6,681 7,108  
                                                                                                                              Intel D850EMVR motherboard (3.06 GHz, Pentium 4 processor with Hyper-Threading Technology)                6,043
                                                                                                                                                                                                                                             
                                                                                                                                                                                                  IBM Power4, 1.3 GHz               4,195
                                                                                                                                                                                                                                3,016
                                                                                                                                                            Intel VC820 motherboard, 1.0 GHz Pentium III processor
                                                                                                                                                                                                                           1,779
                                                                                                                                                           Professional Workstation XP1000, 667 MHz 21264A

  only when the other cores aren’t active
                                                                                                                                                         Digital AlphaServer 8400 6/575, 575 MHz 21264               1,267
                                                                                                  1000                                                                                                          993
                                                                                                                                                           AlphaServer 4000 5/600, 600 MHz 21164
                                                                                                                                                                                                         649
                                                                                                                                                            Digital Alphastation 5/500, 500 MHz
                                                                                                                                                                                                     481
                                                                                                                                                      Digital Alphastation 5/300, 300 MHz
                                                                                                                                                                                               280                                                     23%/year                         12%/year                 9%/year
                                                                                                                                                Digital Alphastation 4/266, 266 MHz
                                                                                                                                                                                           183
                                                                                                                                             IBM POWERstation 100, 150 MHz             117
                                                                                                   100                                       Digital 3000 AXP/500, 150 MHz
                                                                                                                                                                                 80
                                                                                                                                                 HP 9000/750, 66 MHz
                                                                                                                                                                           51

                                                                                                                                        IBM RS6000/540, 30 MHz        24              52%/year
                                                                                                                                       MIPS M2000, 25 MHz
                                                                                                                                                             18
                                                                                                                                 MIPS M/120, 16.7 MHz
                                                                                                                                                          13
                                                                                                    10                         Sun-4/260, 16.7 MHz   9
                                                                                                                             VAX 8700, 22 MHz
                                                                                                                                                  5
                                                                                                          AX-11/780, 5 MHz

                                                                                                               25%/year
                                                                                                     1 1
                                                                                                     1978 1980 1982 1984 1986 1988 1990 1992 1994 1996 1998 2000 2002 2004 2006 2008 2010 2012 2014 2016 2018 2020 2022
                                                                                                                                                                                            
                                                                  Figure 1.1 Growth in processor performance over 45©years.   2026   Brett
                                                                                                                                         chartH.
                                                                                                                                    This          Meyer
                                                                                                                                                plots
                                                                                                                                                      program                        ECSEVAX
                                                                                                                                                               performance relative to the   425, W-26,
                                                                                                                                                                                               11/780      Lecture
                                                                                                                                                                                                       as measured   2 the 8
                                                                                                                                                                                                                     by     SPEC
                                                                                                                                                                                                               
                                                                  integer base benchmarks (see Section 1.8).Prior to the mid-1980s,growth in processor performance was largely technology driven and averaged about
                                                                                                                                                                                                                 
                                                                  25% per year,or doubling performance every 3.5 years.The increase in growth to about 52% starting in 1986,or doubling every 2 years,is attributable to
```

![page 64 image](images/img-064-172.png)

![page 64 image](images/img-064-173.png)

## PDF Page 65

```
Current Trends in Architecture
• System-level performance now comes from
  – Multi-core systems: more, simpler cores for thread-
    level parallelism (TLP)
  – Heterogeneous systems: e.g., {G,N,T}PU to take
    advantage of data-level parallelism (DLP)
  – Large-scale systems: servers manage request-level
    parallelism (RLP) in decoupled tasks
```

![page 65 image](images/img-065-174.png)

![page 65 image](images/img-065-175.png)

## PDF Page 66

```
Design Constraints and Computers
• The targeted application dictates design constraints,
  and therefore design goals
• When are the following constraints important?
   – Cost
   – Performance
      • Latency
         – Best-effort
         – Soft real-time execution
         – Hard real-time execution
      • Throughput
```

![page 66 image](images/img-066-176.png)

![page 66 image](images/img-066-177.png)

## PDF Page 67

```
Design Constraints and Computers
• When are the following constraints important?
  – Power
  – Energy
  – Thermal limits
```

![page 67 image](images/img-067-178.png)

![page 67 image](images/img-067-179.png)

## PDF Page 68

```
Design Constraints and Computers
• When are the following constraints important?
  – Security
  – Reliability, w.r.t.
     • Transient failure
     • Intermittent failure
     • Permanent failure
  – Availability
  – Scalability
```

![page 68 image](images/img-068-180.png)

![page 68 image](images/img-068-181.png)

## PDF Page 69

```
Classes of Computers
• What are the key constraints for:
  – Wearables
     • E.g., smart watches, medical devices
  – Personal mobile devices
     • E.g., smart phones and tablets
  – Embedded systems
     • E.g., vehicles, washing machines, etc, etc
```

![page 69 image](images/img-069-182.png)

![page 69 image](images/img-069-183.png)

## PDF Page 70

```
Classes of Computers
• What are the key constraints for:
  – Desktop computing
     • E.g., workstations and laptops
  – Servers
  – Clusters
     • E.g., data centers, supercomputers
```

![page 70 image](images/img-070-184.png)

![page 70 image](images/img-070-185.png)

## PDF Page 71

```
Parallelism
• Classes of parallelism in applications:
  – Data-Level Parallelism: many data items can be
    independently processed in parallel (DLP)
  – Task-Level Parallelism: different parts of an
    application can be worked on mostly independently
    (ILP, TLP, RLP)
```

![page 71 image](images/img-071-186.png)

![page 71 image](images/img-071-187.png)

## PDF Page 72

```
Parallelism
• Classes of architectural parallelism:
  – Instruction-Level Parallelism (ILP)
  – Vector Processors/Graphic Processor Units (GPUs)
  – Thread-Level Parallelism (TLP)
  – Request-Level Parallelism (RLP)
```

![page 72 image](images/img-072-188.png)

![page 72 image](images/img-072-189.png)

## PDF Page 73

```
Flynn’s Taxonomy
• SISD: single instruction, single data
   – E.g., a single CPU
   – Standard, sequential programming
   – Exploits ILP
• SIMD: single instruction, multiple data
   – E.g., a GPU (or multimedia extensions)
   – Centralized control, but parallel data
     processing elements– great for loops
   – Exploits DLP
```

![page 73 image](images/img-073-190.png)

![page 73 image](images/img-073-191.png)

![page 73 image](images/img-073-192.png)

## PDF Page 74

```
Flynn’s Taxonomy
• MISD: multiple instruction,
  single data
  – Doesn’t exist!
• MIMD: Multiple instruction,
  multiple data
  – E.g., multi-core
    (or multi-processor)
  – Parallel computing paradigm
  – Exploits TLP
```

![page 74 image](images/img-074-193.png)

![page 74 image](images/img-074-194.png)

![page 74 image](images/img-074-195.png)

## PDF Page 75

```
What is Computer Architecture?
• Computer architecture is the art and science of
  – selecting hardware components, and
  – interconnecting hardware components, to
  – satisfy application requirements.
• Three aspects of computer architecture
  – Instruction set architecture (ISA)          Specification
  – Computer organization
                                                Implementation
  – Computer hardware
```

![page 75 image](images/img-075-196.png)

![page 75 image](images/img-075-197.png)

![page 75 image](images/img-075-199.png)

![page 75 image](images/img-075-201.png)

## PDF Page 76

```
Instruction Set Architecture (ISA)
• An ISA is a contract between
   – Software developers, and
   – Hardware designers
• The ISA defines …
   – Functional behavior of a processor
   – HW interface exposed to software
• The ISA typically includes …
   – Assembly language definition
   – Programming model
• Examples of ISAs
   – x86, ARM, MIPS64, PowerPC, SPARC, RISC-V …
```

![page 76 image](images/img-076-202.png)

![page 76 image](images/img-076-203.png)

## PDF Page 77

```
Implementing an ISA
• Implementation means more than ISA design
• Computer organization (a.k.a., micro-
  architecture) has performance implications
  – Pipelining, functional unit design and mix, memory
    hierarchy, branch prediction, etc.
• Example: AMD Ryzen 7 and Intel Core i7
  – Same ISA, different organizations
```

![page 77 image](images/img-077-204.png)

![page 77 image](images/img-077-205.png)

## PDF Page 78

```
Computer Hardware
• Logic design and packaging
   – Manufacturing technology
   – Circuit design strategy
   – Memory interface
• Has implications for
   – Clock rate
   – Power dissipation
   – Die area
   – Cooling requirements
• Example: Intel Core vs Intel Xeon
   – Nearly identical organization, but different clock rates, different memory
     systems, different packing/interconnect, memory system reliability, …
```

![page 78 image](images/img-078-206.png)

![page 78 image](images/img-078-207.png)

## PDF Page 79

```
Architecture in Context
• Recall that computer architecture is
  – Instruction set architecture
  – Computer organization
  – Computer hardware
• An ISA may be used for decades (x86)
  – Future-proof your architecture!
• Architects must therefore be aware of trends in
  – Use: what do users want
  – Technology: what can hardware do
```

![page 79 image](images/img-079-208.png)

![page 79 image](images/img-079-209.png)

## PDF Page 80

```
The Instructions in ISA
• Computers run programs made of simple
  operations called instructions
• The list of instructions offered by the machine is
  the instruction set
• The instruction set is what is visible to the
  programmer
  – Really, to the compiler, although humans can and do
    directly program in assembly language
```

![page 80 image](images/img-080-210.png)

![page 80 image](images/img-080-211.png)

## PDF Page 81

```
Remember! Instructions are data, too
• Two kinds of information in a computer:
  – instructions
  – data
• Instructions are stored as numbers, just like data
• Instructions and data are stored in the memory
• Instruction accesses are memory accesses
```

![page 81 image](images/img-081-212.png)

![page 81 image](images/img-081-213.png)

## PDF Page 82

```
What does an ISA specify?
• Memory addressing
  – Smallest addressable unit, endianness, alignment
• Addressing modes
  – How instructions specify operands
• Types and sizes of operands
• Operations
  – Data transfer and data processing instructions
• Control flow
  – I.e., branch instructions
```

![page 82 image](images/img-082-214.png)

![page 82 image](images/img-082-215.png)

## PDF Page 83

```
Reg-Reg vs Mem-Reg
• Architectures can be
  – Register-register, or
  – Memory-register

• What is the difference?
```

![page 83 image](images/img-083-216.png)

![page 83 image](images/img-083-217.png)

## PDF Page 84

```
                                                              operations.Thisstyleisbestwhentherearemanyaddressingmo
                                                              tions.Thesecondchoicewecallﬁxed,becauseitcombinesthe
                                                              theaddressingmodeintotheopcode.Oftenﬁxedencodingwillhav

Basic Computer Organization
                                                              sizeforallinstructions;itworksbestwhentherearefewaddress
                                                              operations.Thetrade-offbetweenvariableencodingandﬁxeden
                                                              ofprogramsversuseaseofdecodingintheprocessor.Variable

                                                               Operation and Address       Address             Address       Addres
                                                       CPU     no. of operands specifier 1   field 1              specifier n    field n
        Limited number                                        (A) Variable (e.g., Intel 80x86, VAX)
        of fast registers
        for temporary              registers
                                                                Operation      Address      Address       Address
                                                                               field 1       field 2        field 3
        storage
                                                              (B) Fixed (e.g., RISC V, ARM, MIPS, PowerPC, SPARC)

                                                                      Instructions
                                                                Operation      Address areAddress
                                                                                                loaded into the
                                                 PC      IR           instruction
                                                                               specifier register
                                                                                             field (IR)

                                                                      • Using
                                                                Operation            the program
                                                                               Address       Address counter
                                                                                                           Address
                                                                          (PC)    to address
                                                                               specifier 1          memory
                                                                                             specifier 2   field

                                                                      • PCAddress
                                                                Operation
                                                                                is incremented
                                                                                             Address
                                                                                                        by the
                                                                                                           Address
                                                                          instruction size (in bytes)
                                                                               specifier     field 1       field 2for
                                                              (C) Hybrid (e.g.,
                                                                          each     new
                                                                                RISC       instruction
                                                                                      V Compressed   (RV32IC), IBM 360/370, microMIPS
     Large amount of slow
     memory, arranged as an        memory                                 E.g., PC ß PC + 4
                                                              FigureA.18Threebasicvariationsininstructionencoding:variab
                                                              length,andhybrid.Thevariableformatcansupportanynumberof
     array of bytes                                           eachaddressspeciﬁerdeterminingtheaddressingmodeandthe
                                                              speciﬁerforthatoperand.Itgenerallyenablesthesmallestcode
                                                              becauseunusedﬁeldsneednotbeincluded.Theﬁxedformatalway
                                                              numberofoperands,withtheaddressingmodes(ifoptionsexist)spe
                            All instructions and data are data!
                                                              theopcode.Itgenerallyresultsinthelargestcodesize.Althoughtheﬁ
                                                              varyintheirlocation,theywillbeusedfordifferentpurposesbydiffere
                                                              Thehybridapproachhasmultipleformatsspeciﬁedbytheopcode,add
                                                              ﬁeldstospecifytheaddressingmodeandoneortwoﬁeldstospec
                                      © 2026 Brett H. Meyer   address.
                                                                                ECSE 425, W-26, Lecture 2                  28
```

![page 84 image](images/img-084-218.png)

![page 84 image](images/img-084-219.png)

## PDF Page 85

```
Load/Store Architecture (Reg-Reg)
• Workflow
                                                                          CPU
  – Read data from memory and save
                                                     registers
    them in registers
  – Manipulate data in registers
                                                                     PC    IR
  – Save data from registers in memory
                                              load           store
• Only load and store instructions
  can access data in memory                          memory
```

![page 85 image](images/img-085-220.png)

![page 85 image](images/img-085-221.png)

## PDF Page 86

```
Load-store vs Register-memory ISAs
•   RISC architectures are load-store
     –   All ISAs since 1985
     –   Instructions are small, fast operations, and easily pipelined                                        CPU
•   CISC architectures (e.g., Intel x86) can manipulate data in
    registers or in memory                                                            registers
     –   Highly irregular architectures (complex, variable-length instructions)
     –   Practically impossible to pipeline → Slow!
•   CISC programs are shorter
     –   Due to powerful, expressive instructions                                                     PC       IR
     –   But memory today is cheap!
     –   Compilers can’t easily use complex instructions anyways
•   Modern “CISC” machines just translate CISC instructions to RISC
    instructions
     –   E.g., micro-coding for Intel x86                                             memory
     –   CISC aspects of the ISA are maintained for backward compatibility
```

![page 86 image](images/img-086-222.png)

![page 86 image](images/img-086-223.png)

## PDF Page 87

```
RISC-V Example: fibonnaci sequence
.data                     fib:                                # bookkeeping
N: .word 7                    # push the return address       addi a1, a0, 0
Result: .word 0               addi sp, sp, -4                 lw   a0, 0(sp)
                              sw   ra, 0(sp)                  addi sp, sp, 4
.text
main:                        # if i<3, return                 # second recursion
    # read the argument      addi t0, a0, -3                  addi a0, a0, -1
    la   a0, N               bge t0, x0, fibRecurse           addi sp, sp, -4
    lw   a0, 0(a0)           # base case                      sw   a1, 0(sp)
    jal ra, fib              addi a0, x0, 1                   jal ra, fib
                             j fibRet
   la   t0, Result                                            # bookkeeping
   sw   a0, 0(t0)         fibRecurse:                         lw   a1, 0(sp)
                              # first recursion               addi sp, sp, 4
   # end execution            addi a0, a0, -1                 add a0, a0, a1
   li   a7, 10                addi sp, sp, -4
   ecall                      sw   a0, 0(sp)              fibRet:
                              jal ra, fib                     lw   ra, 0(sp)
                                                              addi sp, sp, 4
                                                              ret # jalr x0, ra, 0
```

![page 87 image](images/img-087-224.png)

![page 87 image](images/img-087-225.png)

## PDF Page 88

```
Memory Addressing
•   Memory is generally byte addressable
        – Each byte (8-bits) in memory has a unique address
•   Multiple bytes can be accessed at a time
        – The address specifies the starting byte                                 C
          (the lowest address)

E.g.:
     la     a0, C
     ld     a0, 0(a0)
loads a double word (8 bytes) starting at address N
```

![page 88 image](images/img-088-226.png)

![page 88 image](images/img-088-227.png)

## PDF Page 89

```
Endianness (is awful and I’m sorry)

        Big Endian: MSB of data is placed at the byte with the lowest address.

        Little Endian: MSB of data is placed at the byte with the highest address.

       This course is little endian, along with most of the world!
```

![page 89 image](images/img-089-228.png)

![page 89 image](images/img-089-229.png)

![page 89 image](images/img-089-230.png)

![page 89 image](images/img-089-231.png)

## PDF Page 90

```
Alignment             A-8 ■ AppendixAInstructionSetPrinciples
                                                                                                              © Elsevier 2025
• Some ISAs
  (sometimes)
  require aligned
  memory accesses
• For those that
  don’t, misaligned
  accesses are
  slower              FigureA.5Alignedandmisalignedaddressesofbyte,half-word,word,anddouble-wordobjectsforbyte-
                      addressedcomputers.Foreachmisalignedexamplesomeobjectsrequiretwomemoryaccessestocomplete.
                      Everyalignedobjectcanalwayscompleteinonememoryaccess,aslongasthememoryisaswideastheobject.
                      Theﬁgureshowsthememoryorganizedas8byteswide.Thebyteoffsetsthatlabelthecolumnsspecifythelow-
                      orderthreebitsoftheaddress.

                                                     Evenifdataarealigned,supportingbyte,half-word,andwordaccessesre-
                                                 quiresanalignmentnetworktoalignbytes,halfwords,andwordsin64-bitreg-
```

![page 90 image](images/img-090-232.png)

![page 90 image](images/img-090-233.png)

## PDF Page 91

```
Addressing Modes
• RISC-V supports three addressing modes
  – Register, where the operand is a register
  – Immediate, where the operand is a constant
  – Displacement, where a constant is added to a register to
    form a memory address
• RISC-V does not support
  – PC-relative addressing, sum of two registers, or sum of
    register and a scaled register
  – Automatically incrementing or decrementing registers
```

![page 91 image](images/img-091-234.png)

![page 91 image](images/img-091-235.png)

## PDF Page 92

```
RISC-V Types and Operand Sizes
                        14 ■ ChapterOneFundamentalsofQuantitativeDesignandAnalysis

• 32 general-purpose
                                                                                                       © Elsevier 2025

  registers
  – 32-bits each!
• RISC-V can manipulate
  – Bytes,
  – Half-words,
  – Words, and
  – Double words       Figure1.4RISC-Vregisters,names,usage,andcallingconventions.Inadditiontothe32general-purpo
                       isters(x0ex31),RISC-Vhas32ﬂoating-pointregisters(f0ef31)thatcanholdeithera32-bitsingle-precisionn
                       ora64-bitdouble-precisionnumber.Theregistersthatarepreservedacrossaprocedurecallarelabeled“
                       saved.

                                                    load-storeISAs,suchasARMv8andRISC-V,whichcanaccessmemor
```

![page 92 image](images/img-092-236.png)

![page 92 image](images/img-092-237.png)

## PDF Page 93

```
RISC-V Types and Operand Sizes
                          14 ■ ChapterOneFundamentalsofQuantitativeDesignandAnalysis

                                                                                                         © Elsevier 2025
• 32 floating-point
  registers
  – Size depends on
    implementation!
  – SP, DP, QP

                         Figure1.4RISC-Vregisters,names,usage,andcallingconventions.Inadditiontothe32general-purpo
                         isters(x0ex31),RISC-Vhas32ﬂoating-pointregisters(f0ef31)thatcanholdeithera32-bitsingle-precisionn
                         ora64-bitdouble-precisionnumber.Theregistersthatarepreservedacrossaprocedurecallarelabeled“
                         saved.

                                                      load-storeISAs,suchasARMv8andRISC-V,whichcanaccessmemor
```

![page 93 image](images/img-093-238.png)

![page 93 image](images/img-093-239.png)

## PDF Page 94

```
Operations
• Most software consists of a limited number of unique instructions
• E.g. SPEC92 benchmark indicates (80x86)
    – Loads:        22%
    – Branches:     20%
    – Compare:      16%
    – Store:        12%
    – ALU:          19%
• Five (simple) types make up 89% of all instructions
    – Make these fast!
• Twice as many loads as stores (more reads than writes)
    – Make these fast, too!
• There’s a branch every five instructions (more about this later …)
```

![page 94 image](images/img-094-240.png)

![page 94 image](images/img-094-241.png)

## PDF Page 95

```
Control Flow
• These instructions change the
  sequence of executed instructions
                                                           Address of the instruction in
• E.g.: beq, bne, beqx, bnez, etc …                        memory to execute if the
                                                           condition is true (target);
• Also: jump, jump and link!                               else, fall through to the next
                                                           sequential instruction
if (x != y)
  instruction_a
                                                       BEQZ R1, name
instruction_b

(x stored in R1, y stored in R2)
                                                       condition

       BEQ R1, R2, label
       instruction_a
label: instruction_b
                            How are conditions evaluated?
```

![page 95 image](images/img-095-242.png)

![page 95 image](images/img-095-243.png)

## PDF Page 96

```
Operations in RTL
• Register transfer language (RTL)
  – ¬n transfer n bits, x,y ¬ z means transfer to x and y
  – Subscript means bit selection (like an array of bits)
     • Regs[R4]0 means sign bit of R4
     • Regs[R4]56…63 means least significant byte
  – Mem is an array of bytes in memory
  – Superscript replicates field: 048 is a field of 48 zeros
  – ## concatenates fields
```

![page 96 image](images/img-096-244.png)

![page 96 image](images/img-096-245.png)

## PDF Page 97

```
Operations in RTL
• Example:
  – Regs[R10]32…63 ¬32 (Mem[Regs[R8]]0)24 ##
    Mem[Regs[R8]]

  – byte at memory location addressed by the contents
    of register R8 is sign extended to form a 32-bit
    quantity that is stored in the lower half of register
    R10 (the upper half of R10 is unchanged)
```

![page 97 image](images/img-097-246.png)

![page 97 image](images/img-097-247.png)

## PDF Page 98

```
RISC-V Instruction Formats
                                   Figure1.6Floating-pointinstructionsforRISC-V.RISC-Vhasabasesetofinstructions(R64I)andoffers

• R: reg-reg operations            extensionsforsingle-precisionﬂoatingpoint(RVF)anddouble-precisionﬂoatingpoint(RVD).DP,Doublep
                                   SP,singleprecision.

• I: loads and                                          31                    25 24         20 19       15 1412 11
                                                                                                                                         © Elsevier 2025
                                                                                                                                          7 6    0
                                                                   funct7               rs2          rs1      funct3          rd            opcode R-type

  immediate operations                                                   imm [11:0]                  rs1      funct3          rd            opcode I-type

• S: stores                                                      imm [11:5]             rs2          rs1      funct3       imm [4:0]        opcode S-type

                                                           imm [12] imm [10:5]          rs2          rs1      funct3      imm [4:1|11]      opcode B-type

• B: branches                                                                     imm [31:12]                                 rd            opcode U-type

• U: wide immediate
                                                                            imm [20|10:1|11|19:12]                            rd            opcode J-type

                                   Figure1.7ThebaseRISC-Vinstructionsetarchitectureformats.Allinstructionsare32bitslong.TheRf
                                   forintegerregister-to-registeroperations,suchasADD,SUB,andsoon.TheIformatisforloadsandim

• J: jump (and link)               operations,suchasLDandADDI.TheBformatisforbranchesandtheJformatisforjumpsandlink.TheS
                                   forstores.Havingaseparateformatforstoresallowsthethreeregisterspeciﬁers(rd,rs1,rs2)toalwaysb
                                   samelocationinallformats.TheUformatisforthewideimmediateinstructions(LUI,AUIPC).

            This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)
```

![page 98 image](images/img-098-248.png)

![page 98 image](images/img-098-249.png)

## PDF Page 99

```
Data Transfer Operations
   16 ■ ChapterOneFundamentalsofQuantitativeDesignandAnalysis

                                                                            © Elsevier 2025
```

![page 99 image](images/img-099-250.png)

![page 99 image](images/img-099-251.png)

## PDF Page 100

```
Arithmetic and Logical Operations          © Elsevier 2025
```

![page 100 image](images/img-100-252.png)

![page 100 image](images/img-100-253.png)

## PDF Page 101

```
Control Operations

                                                                                                            © Elsevier 2025

           Figure1.5SubsetoftheinstructionsinRISC-V.RISC-Vhasabasesetofinstructions(R64I)andoffersoptional
           extensions:multiply-divide(RVM),single-precisionﬂoatingpoint(RVF),double-precisionﬂoatingpoint(RVD).This
           ﬁgureincludesRVMandthenextoneshowsRVFandRVD.AppendixAdetailsRISC-V.

 This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)                                                                   Copyright Elsevier 2025
```

![page 101 image](images/img-101-254.png)

![page 101 image](images/img-101-255.png)

## PDF Page 102

```
                                                                   1.3 DeﬁningComputerArchitecture ■ 17

Floating-point Operations
                                                                                                   © Elsevier 2025

    Figure1.6Floating-pointinstructionsforRISC-V.RISC-Vhasabasesetofinstructions(R64I)andoffersoptional

    extensionsforsingle-precisionﬂoatingpoint(RVF)anddouble-precisionﬂoatingpoint(RVD).DP,Doubleprecision;
    SP,singleprecision.
```

![page 102 image](images/img-102-256.png)

![page 102 image](images/img-102-257.png)

## PDF Page 103

```
Trends in Technology
• Why do trends matter?
  – HPC design cycles are long
  – Poor planning misses opportunities
  – ISAs need to adapt to survive
```

![page 103 image](images/img-103-258.png)

![page 103 image](images/img-103-259.png)

## PDF Page 104

```
Trends in IC Technology
• A historical transistor density increase of
  ~35% / yr
• A historical die size increase of 10% – 20% / yr
• The combined effect:
  – Transistors/chip up 40% – 55% / yr (Moore’s Law)
• Moore’s Law is slowing (long live Moore’s Law)
  – Transistors/chip increases at a much lower rate now
```

![page 104 image](images/img-104-260.png)

![page 104 image](images/img-104-261.png)

## PDF Page 105

```
Trends in Memory and Storage Tech
• DRAM density growth is slowing
  – A historical 4x increase / yr
  – Now, 10 years to quadruple from 8Gb to 32Gb
• Flash is emerging as a strong complement
  – Capacity doubles every 3 years
  – Up to 90% cheaper bit per than DRAM
• Magnetic storage density has stalled
  – A historical rapid increase, up to 100% per year
  – Now, less than 5% per year, but still >99% cheaper per bit
```

![page 105 image](images/img-105-262.png)

![page 105 image](images/img-105-263.png)

## PDF Page 106

```
Performance Trends
• Bandwidth or throughput:
  – Total amount of work done in a given time
  – E.g., instructions-per-cycle (IPC) for CPUs
  – E.g., GB/s for SSD transfer
• Latency or response time:
  – Time between start and completion of an event
  – E.g., ns for DRAM access
  – E.g., µs for SSD access
```

![page 106 image](images/img-106-264.png)

![page 106 image](images/img-106-265.png)

## PDF Page 107

```
What’s more important?
• What’s more important:
  capacity, bandwidth, or latency?
  – For DRAM?
  – For Flash?
• What about for CPUs?
  Bandwidth, or latency?
```

![page 107 image](images/img-107-266.png)

![page 107 image](images/img-107-267.png)

## PDF Page 108

```
Bandwidth and Latency Trends                     22 ■ ChapterOneFundamentalsofQuantitativeDesignandAnalysis

                                                                                       100000

• Latency has improved 5 – 64x
                                                                                                                                        © Elsevier 2025

  – But not at all in the last 5 years                                                               10000
                                                                                                                                          Network

                                                                             Relative Bandwidth Improvement
• Bandwidth, 450 – 80,000x                                                                                    1000
                                                                                                                          Memory
                                                                                                                                                Microprocessor

                                                                                                                                        Disk

                                                                                                               100

                                                                                                                10
                                                                                                                                       (Latency improvement
                                                                                                                                    = Bandwidth improvement)

                                                                                                                 1
                                                                                                                     1                 10                    100

                                                                                                                             Relative Latency Improvement

                                                 Figure1.9Log-logplotofbandwidthandlatencymilestonesinFigure1.10relativetothe
                                                 thatlatencyimprovedby5!to64!,whilebandwidthimprovedbyabout450!to80,000!.I
                                                 lastedition,bandwidthimprovedforalltechnologiesfrom14%to100%,butlatencydid
                                                 latencyincreasedfordisksandmicroprocessors.Fordisks,thesame15,000RPMdiskatthesam
```

![page 108 image](images/img-108-268.png)

![page 108 image](images/img-108-269.png)

## PDF Page 109

```
Power killed the CPU star
                      28 ■ ChapterOneFundamentalsofQuantitativeDesignandAnalysis
                                                                                                                                       © Elsevier 2025

• 40% / yr during                        10000
                                                                                                                             Intel Xeon
                                                                                                     Intel Pentium4 Xeon 3300 MHz in 2010
                                                                                                      3200 MHz in 2003   (turbo 3600 MHz)
                                                                                                                                           2%/year(turbo)

  the RISC era                                                                          Intel Pentium III
                                                                                       1000 MHz in 2000
                                                                                                                             0%/year             Intel Xeon
                                                                                                                                             3200 MHz in 2022
                                                                                                                                             (turbo 5100 MHz)
                                         1000

  – Until 2003!                                                          Digital Alpha 21164A
                                                                           500 MHz in 1996

• Now, 2% / yr
                                                                Digital Alpha 21064              40%/year

                      Clock rate (MHz)
                                                                 150 MHz in 1992

                                          100

  – Thanks to turbo                                         MIPS M2000
                                                           25 MHz in 1988

                                            10                          Sun-4 SPARC
                                                                       16.7 MHz in 1986

                                                            15%/year

                                                 Digital VAX-11/780
                                                   5 MHz in 1978

                                             1
                                           19
                                           19
                                           19
                                           19
                                           19
                                           19
                                           19
                                           1978
                                             80
                                             82
                                             84
                                             86
                                             88
                                             90
                                           19
                                           19
                                           19
                                           20
                                           20
                                           20
                                           2092
                                             94
                                             96
                                             98
                                             00
                                             02
                                             04
                                             06
                                           20
                                           20
                                           20
                                           20
                                           20
                                           20
                                           20
                                           2008
                                             10
                                             12
                                             14
                                             16
                                             18
                                             20
                                             22

                      Figure1.11GrowthinclockrateofmicroprocessorsinFigure1.1.Between1978and1986,theclockrate
                      improvedlessthan15%peryearwhileperformanceimprovedby22%peryear.Duringthe“renaissanceperiod”of

                      52%performanceimprovementperyearbetween1986and2003,clockratesshotupalmost40%peryear.Since
                      then,theclockratehasbeennearlyﬂat.Since2008IntelhasofferedTurbomode,wherethechipcanrun
                      temporarilyatahigherclockrateuntilitgetstoowarm.EvenTurbomodehasonlyincreasedabout2%peryear
```

![page 109 image](images/img-109-270.png)

![page 109 image](images/img-109-271.png)

## PDF Page 110

```
Power
• Problem: get power in, get power out
    – Hundreds of pins for VDD and ground
    – Heat spreaders, sinks, fans, vapor or water cooling, for heat removal

• Thermal Design Power (TDP)
    – Characterizes maximum sustained power consumption
    – Used as target for power supply and cooling system
• Clock frequency (and VDD) can be reduced dynamically to limit power
```

![page 110 image](images/img-110-272.png)

![page 110 image](images/img-110-273.png)

![page 110 image](images/img-110-274.png)

![page 110 image](images/img-110-275.png)

## PDF Page 111

```
Power in Integrated Circuits
• Total Power = Dynamic Power + Static Power
• Dynamic (switching) power
  – Power consumed charging and discharging
    capacitances in ICs
• Static power
  – Power dissipated when circuits aren’t switching
  – Also called “leakage” power
```

![page 111 image](images/img-111-276.png)

![page 111 image](images/img-111-277.png)

## PDF Page 112

```
Power and Energy
• Energy required to change a 0 to a 1 (or vv):

• There, power is proportional to:

         C : load capacitance; V : supply voltage; f : clock frequency
```

![page 112 image](images/img-112-278.png)

![page 112 image](images/img-112-279.png)

![page 112 image](images/img-112-280.png)

![page 112 image](images/img-112-281.png)

![page 112 image](images/img-112-282.png)

![page 112 image](images/img-112-283.png)

## PDF Page 113

```
Power and Energy
• Slowing clock reduces power
  – But not energy
  – Dynamic frequency scaling (DFS)
• Reducing VDD saves both
  – Requires a reduction in frequency
  – Dynamic voltage and frequency scaling (DVFS)
```

![page 113 image](images/img-113-284.png)

![page 113 image](images/img-113-285.png)

![page 113 image](images/img-113-286.png)

![page 113 image](images/img-113-287.png)

![page 113 image](images/img-113-288.png)

![page 113 image](images/img-113-289.png)

## PDF Page 114

```
Power and energy saving strategies
• DVFS, when possible
  – Low VDD makes this challenging
• Use low-power sleep modes when idle
  – Devices are often not usable in these cases
  – Returning to active mode takes time
• Integrate specialized hardware for common tasks
  – Digital signal processing CPUs, or ASICs
```

![page 114 image](images/img-114-290.png)

![page 114 image](images/img-114-291.png)

## PDF Page 115

```
                                                  straints.Thisobservationhasledarchitectstor

Power and energy saving strategies                cessors’designinthesearchforagreaterene
                                                      Figure1.13,whichliststheenergycosto
                                                  computer,revealssurprisinglylargeratios.Fo
• Reconsider what is computed and how             additionuses50timesasmuchenergyasa
  – E.g., 8-bit integer AI instead of 32-bit FP AI
                         Operation                  Energy (pJ)  Relative Energy
            Int8add                                      0.007                 1           1       1
            Int32 add                                    0.030                 4           2           4
            BFloat16 add                                 0.110               16            3                     16
            IEEEFP16add                                 0.160               23            4                         23
            IEEEFP32add                                 0.380               54            5                               54
            Int8multiply                                 0.070               10
                                                                                             6                    10
            Int32multiply                                1.480              211
            BFloat16multiply                             0.210               30            7
            IEEEFP16multiply                            0.340               49            8                          30
            IEEEFP32multiply                            1.310              187            9                               49
            32bread8KBSRAM                             7.500            1,071           10
            32bread1MBSRAM                           14.000             2,000
                                                                                            11
                                                                                            12
            32bread DDR4DRAM                        1,300.000          185,714
                                                                                            13
                                                                   © Elsevier 2025
                                                                                                 1           10              10
```

![page 115 image](images/img-115-292.png)

![page 115 image](images/img-115-293.png)

## PDF Page 116

```
Power and global climate change
• Energy = # of computers x power x time
• CO2 equivalent emissions (CO2e)
  = Energy in KWh x CO2e / KWh
  – CO2e / KWh varies 5–10x depending on source
• The environmental impact is relatively low in
  Québec (e.g., MILA), but much higher elsewhere!
```

![page 116 image](images/img-116-294.png)

![page 116 image](images/img-116-295.png)

## PDF Page 117

```
Cost Trends
• There are two types of cost related to IC design
  – Non-recurring design costs
  – Recurring manufacturing and testing costs
     • Raw materials
     • Incremental testing
     • Packaging
     • Manufacturing losses
```

![page 117 image](images/img-117-296.png)

![page 117 image](images/img-117-297.png)

## PDF Page 118

```
Non-recurring Design Costs

                                                                                                                                               © Elsevier 2025
Figure 1.17 Nonrecurring engineering (NRE) costs for different technology nodes over time.Reviewing the        legend bottom up,IP qualiﬁcation is
                                                              ©   2026   Brett  H.  Meyer                              ECSE 425,     Lecture2
                                                                                                                                          W-26,                   62
the cost validating the IP blocks   licensed for the chip;
                                                          architecture  is the logical
                                                                                       design   of the chip; veriﬁcation is  checking the chip against the
                                                                                                                                        
design speciﬁcation;physicalis the physicaldesign ofthe layout ofthe chip;software is the low-levelsoftware that is unique to the design (drivers,
                                                                                                                                                       1.6
```

![page 118 image](images/img-118-298.png)

![page 118 image](images/img-118-299.png)

![page 118 image](images/img-118-300.png)

## PDF Page 119

```
                Inthissectionwefocusonthecostofdies,summarizingthekeyissuesin
               Cost     current
                     ofdie þ   computers.
                                Cost oftestingdieþCostofpackagingandfinaltest
           testingandpackagingattheend.
ed circuit¼                 Althoughthecostsofintegratedcircuitshavedroppedexponentially,the
       What does a chip cost?
                                               Finaltestyield
                Learninghowtopredictthenumberofgoodchipsperwaferrequiresﬁrst
                         basicprocessofsiliconmanufactureisunchanged:Awaferisstilltestedand
           learninghowmanydiesﬁtonawaferandthenlearninghowtopredicttheper-
                         choppedintodiesthatarepackaged(seeFigures1.14e1.16).Thereforethecost
     Inthissectionwefocusonthecostofdies,summarizingthekeyissuesin
           centageofthosethatwillwork.Fromthereitissimpletopredictcost:
                         ofapackagedintegratedcircuitis
 estingandpackagingattheend.
                                                           Costofwafer
     Learninghowtopredictthenumberofgoodchipsperwaferrequiresﬁrst
 PhotographofanIntelSapphireRapidsmicroprocessordie,whichisevaluatedinChapter4.
                                  CostCost   ofdie
                                        ofdie¼      þCostoftestingdieþCostofpackagingandIt                       is test
                                                                                                                           final
     2 Costofintegrated circuit¼              Diesperwafer#Dieyield
 earninghowmanydiesﬁtonawaferandthenlearninghowtopredicttheper-
mm   .                                                                   Finaltestyield
centageofthosethatwillwork.Fromthereitissimpletopredictcost:
                Themostinterestingfeatureofthisinitialtermofthechipcostequationisits
                              Inthissectionwefocusonthecostofdies,summarizingthekeyissuesin
           sensitivitytodiesize,shownbelow.Costofwafer
                       Costofdie¼
                         testingandpackagingattheend.
                Thenumber    ofdiesperwafer  isapproximatelytheareaof                 thewaferdivided
                        However,thisformulagivesonlythemaximumnumberofdiesperwafer.
                                        Dies  perwafer  #Dieyield
                              Learninghowtopredictthenumberofgoodchipsperwaferrequiresﬁrst
           bytheareaofthedie.Itcanbemoreaccuratelyestimatedby
                   Thecriticalquestionis:Whatisthefractionofgooddiesonawafer,orthedie
     Themostinteresting   featureofthisinitialtermofthechip       costequationisits
                         learninghowmanydiesﬁtonawaferandthenlearninghowtopredicttheper-
                   yield?Asimplemodelofintegratedcircuityield,whichassumesthatdefects
                                                                        2
                                        p#ðWaferdiameter=2Þ p#Waferdiameter
 ensitivitytodiesize,shownbelow.
                         centageofthosethatwillwork.Fromthereitissimpletopredictcost:
                    Diesper wafer¼                                     & p!!!!!!!!!!!!!!!!!!!!!!!! 
                   arerandomlydistributedoverthewaferandthatyieldisinverselyproportional
                                                   Diearea
     Thenumberofdiesperwaferisapproximatelytheareaofthewaferdivided       2#Diearea
                                                                             Costofwafer
                   tothecomplexityofthefabricationprocess,leadstothefollowing:
bytheareaofthedie.Itcanbemoreaccuratelyestimatedby
                TheﬁrsttermistheratioofCost
                                                 waferofdie¼   2
                                                        area(prDies
                                                                     )todie
                                                                           perarea.
                                                                                  wafer   The    second
                                                                                              #Die  yieldcompen-N
           satesfortheDie  yield¼Wafer
                          “square
                              p   pegina
                                #ðWafer        yield
                                              round    "2
                                                      hole”
                                            diameter=2Þ  1=ð1   þ  Defects
                                                             problemdrectangular
                                                                p  #             perunitarea
                                                                       Waferdiameter             dies" Die
                                                                                                        near    areaÞ
                                                                                                              the pe-
         Diesper wafer¼Themostinterestingfeature      & ofthis   initialterm
                                                                    p!!!!!!!!!!!!!!!!!!!!!!!!
           ripheryofroundwafers.Dividingthecircumference(pd)bythediagonalofa      ofthechipcostequationisits
                        ThisBose-Einstein
                                       Dieareaformulaisanempirical
                         sensitivitytodiesize,shownbelow.                model
                                                                        2#Die      area developedbylookingatthe
           squaredieisapproximatelythenumberofdiesalongtheedge.
                   yieldofmany   manufacturing 2
                              Thenumber             lines(Sydow,     2006),anditstillappliesthewafer today.Wafer
     Theﬁrsttermistheratio  ofwaferofdiesperwafer      isapproximatelytheareaof
                                             area(pr)todiearea.     Thesecondcompen-                                  divided
                   yieldaccountsforwafersthat©are    completely
                                                             Brett H. Meyerbad     andsoindividual
                         bytheareaofthedie.Itcanbemoreaccuratelyestimatedby                        diesneednot 63
 atesforthe“squarepeginaroundhole”problemdrectangular
                                                        2026                     diesnearthepe-     ECSE 425, W-26, Lecture 2
 mple Findthe      numberofdiesper300mm(30cm)waferforadiethatis1.5cmonaside
                   betested.Forsimplicity,we’lljustassumethewaferyieldis100%.Defectsper
 ipheryofroundwafers.Dividingthecircumference(pd)bythediagonalofa                 2
```

![page 119 image](images/img-119-301.png)

![page 119 image](images/img-119-302.png)

![page 119 image](images/img-119-303.png)

## PDF Page 120

```
 From silicon ingots …

[Credit: Mission Silicon, Inc]
```

![page 120 image](images/img-120-304.png)

![page 120 image](images/img-120-305.png)

![page 120 image](images/img-120-306.png)

![page 120 image](images/img-120-307.png)

## PDF Page 121

```
 ve portionofthemarket.Indeed,withPMDs’relianceonsystemsona
    Althoughthecostsofintegratedcircuitshavedroppedexponentially,the
 ),thecostoftheintegratedcircuitsismuchofthecostofthePMD.Thus
  sicprocessofsiliconmanufactureisunchanged:Awaferisstilltestedand

         … to wafers and dice (dies?)
 esignersmustunderstandthecostsofchipstounderstandthecostsof
  oppedintodiesthatarepackaged(seeFigures1.14e1.16).Thereforethecost
mputers.
 apackagedintegratedcircuitis
ghthecostsofintegratedcircuitshavedroppedexponentially,the
              CostofdieþCostoftestingdieþCostofpackagingandfinaltest
         • In 2022, a 300 mm (diameter) wafer cost …
essofsiliconmanufactureisunchanged:Awaferisstilltestedand
d circuit¼
                                            Finaltestyield
 todiesthatarepackaged(seeFigures1.14e1.16).Thereforethecost                                                                        1.6 TrendsinCost    ■  3
gedintegratedcircuitis
                  – @7 nm: $10,000
    Inthissectionwefocusonthecostofdies,summarizingthekeyissuesin
    CostofdieþCostoftestingdieþCostofpackagingandfinaltest
 stingandpackagingattheend.
¼
    Learninghowtopredictthenumberofgoodchipsperwaferrequiresﬁrst
                                 Finaltestyield
                  – @5 nm: $16,000
 arninghowmanydiesﬁtonawaferandthenlearninghowtopredicttheper-
 sectionwefocusonthecostofdies,summarizingthekeyissuesin
  ntageofthosethatwillwork.Fromthereitissimpletopredictcost:
 packagingattheend.
                                              Costofwafer
  ghowtopredictthenumberofgoodchipsperwaferrequiresﬁrst
                      Costofdie¼
                                      Diesperwafer#Dieyield
  wmanydiesﬁtonawaferandthenlearninghowtopredicttheper-
thosethatwillwork.Fromthereitissimpletopredictcost:
    Themostinterestingfeature   ofthisinitialtermofthechipcostequationisits
 nsitivitytodiesize,shownbelow.
                                   Costofwafer
           Costofdie¼
    Thenumber   ofdiesperwaferisapproximatelytheareaof        thewafer
                                                             Figure1.16This             divided
                                                                              300mmdiameter   waferofRISC-VdieswasdesignedbySiFive.ASiFiveFU7402025
                                                                                                                                                             dieis5.58mm
                            Dies perwafer #  Die yield                                                                                    ©   Elsevier
ytheareaofthedie.Itcanbemoreaccuratelyestimatedby12.17mm.Thewafercontains1040dies.

  stinterestingfeatureofthisinitialtermofthechip
                                                         2 costequationisits
                            p#ðWaferdiameter=2Þ p#WaferExample       diameterFindthedieyieldfordiesthatare1.5cmonasideand1.0cmonaside,assumin
 todiesize,shownbelow.
        Diesper wafer¼                                  & p!!!!!!!!!!!!!!!!!!!!!!!! 
                                      Die area                    2#
 mberofdiesperwaferisapproximatelytheareaofthewaferdivided  Die  area       adefectdensityof0.012percm2andNis35.
                                                                              Answer Thetotaldieareasare2.25and1.00cm2.Forthelargerdie,theyieldis
 ofthedie.Itcanbemoreaccuratelyestimatedby 2
    Theﬁrsttermistheratioofwaferarea(pr)todie©  area.
                                                                2026The
                                                                       Brettsecond
                                                                             H. Meyer    compen-                        ECSE   425, $
                                                                                                                                    W-26,     Lecture   2       65
                                                                                                         Dieyield¼1=ð1  þ0:012   2:25Þ35$270¼109
 tesforthe“squarepeginaroundhole”    2problemdrectangulardiesnearthepe-
                  p#ðWaferdiameter=2Þ p#Waferdiameter                                 Forthesmallerdie,theyieldis
```

![page 121 image](images/img-121-308.png)

![page 121 image](images/img-121-309.png)

![page 121 image](images/img-121-310.png)

## PDF Page 122

```
Yield!
```

![page 122 image](images/img-122-311.png)

![page 122 image](images/img-122-312.png)

![page 122 image](images/img-122-313.png)

## PDF Page 123

```
Silicon area matters a lot for yield
Example
• Assume a 300 mm wafer, defect density of
  0.012/cm2, and N = 35 (i.e., 5 nm process)
• What’s the yield for dice that are:
  – 1.0 cm x 1.0 cm, and
  – 1.5 cm x 1.5 cm
```

![page 123 image](images/img-123-314.png)

![page 123 image](images/img-123-315.png)

## PDF Page 124

```
                      Diesper wafer¼  p#ð30=2Þ 2
                                                             p  #  30              p!!!!!!!!!!!!!!!!!!!!!!!!
                                                                                & 706:9        94:2             
                    Dies per  wafer¼            Die&area
                                                          p !!!!!!!!!!!!!!!!!        2#
                                                                                ¼ cmon   &   Diearea   ¼270
ample Findthedieyieldfordiesthatare    1.5cm  on aside    and    1.0        a  side,    assuming
       Silicon area matters a lot for yield
                                             2:25
                                              2             2#2:25  2          2:25 2:12
                  Theﬁrst  termistheratioofwafer
          adefectdensityof0.012percm              area(pr)todiearea.Thesecondcompen-
                                                andNis35.
                 Becausetheareaofthelarger
              satesforthe“squarepeginarounddieis2.25
                                                      hole”
                                                       2
                                                                    timesbigger,thereareroughly2.25
                                                              problemdrectangular                diesnearthepe-
 nswer Thetotal    dieareasare2.25and1.00cm.Forthelargerdie,theyieldis
       • Small chip
              asmanysmallerdiesperwafer(640/270¼2.37):
              ripheryofroundwafers.Dividingthecircumference(pd)bythediagonalofa
              squaredieisapproximatelythenumberofdiesalongtheedge.
                           Dieyield¼1=ð1   þ0:012              35
                                                     2 $2:25Þ $270¼109
                                         p#ð30=2Þ         p#30               706:9 94:2
                    Dies
 00mmdiameterwafer    per
                         of   wafer¼
                            RISC-V                    &p
                                   dieswasdesignedby     !!!!!!!!!!!!!!!!!
                                                           SiFive.   ASiFive ¼ FU740&  dieis5.58   ¼640mm$
                                             1:00
             Forthesmallerdie,theyieldis
fercontains1040dies.                                      2#1:00              1:00 1:41
 Example Findthenumberofdiesper300mm(30cm)waferforadiethatis1.5cmonaside
                                                                     35
                           Die yield¼1=ð1    0:012
              andforadiethatis1.0cmonaside.
                                               þ        $ 1:00Þ        $640¼427
                                             2
       • Big chip
     Answer       Thebottomlineisthenumberof
                   Whendieareais2.25
ample Findthedieyieldfordiesthatarecm : 1.5gooddiesperwafer.Only40%ofthelarge
                                                      cmonasideand1.0cmonaside,assuming
               diesaregood,buttwo-thirdsofthesmalldiesaregood.Thereareaboutfour
               adefectdensityof0.012percm 2
                                                   andNis35.
                                                       2
                                             #
                                            p  ð30=2Þ      p#30              706:9 94:2
               timesasmanygooddiesforthesmallerchipthatisalittleunderhalfthearea.
er (brett.meyer@mcgill.ca) Diesper wafer¼             2 p
                                                         &  !!!!!!!!!!!!!!!!!¼      &      ¼270                   Copyright Elsevier
 nswer Thetotaldieareasare2.25and        2:25
                                                 1.00cm.For                   2:25 2:12is
                                                                 thelargerdie,theyield
                                                             2#2:25
                   Becausetheareaofthelarger
                           Die yield¼1=ð1  þ   dieis2.25
                                                  0:012 $  2:25Þ   timesbigger,
                                                                       35
               Althoughmanymicroprocessorsfallbetween1.00and2.25cm $270¼109  thereareroughly2.25
                                                                                                  2
                                                                                                   ,low-end
               asmanysmallerdiesperwafer(640/270¼2.37):
           embedded32-bitprocessorsaresometimesassmallas0.05cm                  2
                                                                                           ,processorsused
       • 4x more small chips work than large ones!
              Forthesmallerdie,theyieldis
           forembeddedcontrol(forinexpensiveIoTdevices)areoftenlessthan0.01cm
                                         p#ð30=2Þ
                                                      2
                                                              p#35  30           706:9     94:2
                                                                                                              2
                                                                                                                ,
                     Dies
           andhigh-end   per
                           Diewafer¼
                                yield¼1=ð1
                          server              þ0:012
                                 andGPUchipscanbe  &
                                                         $ p !!!!!!!!!!!!!!!!!
                                                             1:00Þ
                                                            as  large     as
                                                                            $    ¼ 2.The
                                                                                 640¼427
                                                                                 8cm      & maximumsize
                                                                                                     ¼640
                                              1:00             2#1:00              1:00 1:41
           thatachipcanbereplicatediscalledthereticlelimitdtheareathatcanbeexposed
              Thebottomlineisthenumberofgooddiesperwafer.Only40%ofthelarge                 2 Lecture 2
           bythelithographyequipmentinasingle
                                                   © 2026mask
                                                          Brett H.stepdwhich
                                                                    Meyer             isaround 8.5
                                                                                                ECSE  cm
                                                                                                     425,   .
                                                                                                          W-26,             68
           diesaregood,buttwo-thirdsofthesmalldiesaregood.Thereareaboutfour
               GiventhetremendouspricepressuresoncommodityproductssuchasDRAM
```

![page 124 image](images/img-124-316.png)

![page 124 image](images/img-124-317.png)

![page 124 image](images/img-124-318.png)

![page 124 image](images/img-124-319.png)

## PDF Page 125

```
Reducing the Cost of Computers
• Time: process refinement, or yield learning
  – Better yield
  – Lower manufacturing cost
• Manufacturing volume
  – As yield improves, increase volume
  – 10% cost decrease for doubling volume
• Commoditization
  – When all processors are basically the same, cost falls
  – E.g., low-end computers (desktop, laptop, mobile, …)
```

![page 125 image](images/img-125-320.png)

![page 125 image](images/img-125-321.png)

## PDF Page 126

```
Reducing the Cost of Computers
• Redundancy and “binning”
  – Design such that dice with defects can still be sold
  – E.g., turn off faulty components, turn down clock, etc
• Chiplet-based design
  – Build a multi-chip system
  – Make some parts in aggressive processes
  – Others, in older, cheaper, higher yield ones!
```

![page 126 image](images/img-126-322.png)

![page 126 image](images/img-126-323.png)

## PDF Page 127

```
DRAM Cost Trends
```

![page 127 image](images/img-127-324.png)

![page 127 image](images/img-127-325.png)

![page 127 image](images/img-127-326.png)

## PDF Page 128

```
Trends in Dependability
• Historically, IC dependability only mattered in
  specific application domains
• While memory systems have long used
  redundancy …
  – E.g., redundant information to resist transient upset
  – E.g., redundant cells to resistant permanent failure
• … now designers are concerned with logic failure
```

![page 128 image](images/img-128-327.png)

![page 128 image](images/img-128-328.png)

## PDF Page 129

```
Dependability
• How do we measure dependability?
  – With popularity of Internet Services, this became
    concrete through Service Level Agreements (SLA)
  – E.g., Bell may have SLAs with business clients
    (but not with me)
• This results in two measures:
  – Reliability
  – Availability
```

![page 129 image](images/img-129-329.png)

![page 129 image](images/img-129-330.png)

## PDF Page 130

```
Service Level Agreements (SLAs)
• Provider pays a penalty to the customer when
  downtime > threshold over a given period
• Two states
 1. Service accomplishment (service delivered as spec.)
 2. Service interruption (service deviates from spec.)
  – Service failures: state 1->2 (à Reliability)
  – Service restoration: state 2->1 (à Availability)
```

![page 130 image](images/img-130-331.png)

![page 130 image](images/img-130-332.png)

## PDF Page 131

```
Quantifying Reliability
• Mean Time To Failure (MTTF)
  – On average, how long until failure?

• Failures in Time (FIT)
  – On average, how many failures per 109 hours?
```

![page 131 image](images/img-131-333.png)

![page 131 image](images/img-131-334.png)

## PDF Page 132

```
Quantifying Reliability
• We have a system with MTTF of 2,000,000 hrs;
  What is its FIT?
  – MTTF: On average, how long until failure?
  – FIT: On average, how many failures per 109 hours?
• Rate of failure = 1 / MTTF (# failures per hr)
                  = 0.5E-6
• FIT = rate x 109 = 500
```

![page 132 image](images/img-132-335.png)

![page 132 image](images/img-132-336.png)

## PDF Page 133

```
Dependability Example
• Example: disk subsystem
  – 10 disks, each rated at 1,000,000 hour MTTF
  – 1 ATA controller, 500,000 hour MTTF
  – 1 power supply, 200,000 hour MTTF
  – 1 fan, 200,000 hour MTTF
  – 1 ATA cable, 1,000,000 hour MTTF
• If we assume failures are
  – Independent
  – Exponentially distributed (i.e., failure rate is constant)
```

![page 133 image](images/img-133-337.png)

![page 133 image](images/img-133-338.png)

## PDF Page 134

```
Dependability Example
                                                             1.7 Dependability ■ 45
• Key: failure rate of a system = sum of rate of components

                                  1        1       1       1         1
   Failureratesystem ¼10"          þ       þ       þ       þ
                             1;000;000 500;000 200;000 200;000 1;000;000
                     10þ2þ5þ5þ1        23               23;000
                   ¼                    ¼             ¼
                      1;000;000hours   1;000;000   1;000;000;000hours

       or23,000FIT.TheMTTFforthesystemisjusttheinverseofthefailurerate
                                 1            1;000;000;000hours
          MTTFsystem ¼                     ¼                       ¼43;500hours
                         Failureratesystem           23;000

       orjustunder5years.

          Theprimarywaytocopewithfailureisredundancy,eitherintime(repeatthe
```

![page 134 image](images/img-134-339.png)

![page 134 image](images/img-134-340.png)

## PDF Page 135

```
Reliability
• Reliability is defined as                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  <latexit sha1_base64="OmOhbK3ZWUtbOBsAK9cG72sncVQ=">AAAB9XicbVBNS8NAEN3Ur1q/qh69LBahvZREpHpRil48VukXtLFstpt26WYTdidKCf0fXjwo4tX/4s1/47bNQVsfDDzem2FmnhcJrsG2v63Myura+kZ2M7e1vbO7l98/aOowVpQ1aChC1faIZoJL1gAOgrUjxUjgCdbyRjdTv/XIlOahrMM4Ym5ABpL7nBIw0sN9EUr4EtdUsX4FpV6+YJftGfAycVJSQClqvfxXtx/SOGASqCBadxw7AjchCjgVbJLrxppFhI7IgHUMlSRg2k1mV0/wiVH62A+VKQl4pv6eSEig9TjwTGdAYKgXvan4n9eJwb9wEy6jGJik80V+LDCEeBoB7nPFKIixIYQqbm7FdEgUoWCCypkQnMWXl0nztOxUypW7s0L1Oo0ji47QMSoiB52jKrpFNdRAFCn0jF7Rm/VkvVjv1se8NWOlM4foD6zPH73mkL4=</latexit>

                        R(t) = P r(T > t)
   – Here, T is the time that failure occurs
                                 ! →
                    <latexit sha1_base64="PM5cu5rTlfe7mw7CQdhmnkrXyWA=">AAACC3icbZDLSgMxFIYz9VbrrerSTWgR6qbMiFQ3QlEQN0KV3qCtJZNm2tBMZkjOCGWYvRtfxY0LRdz6Au58G9PLQlt/CHz85xxOzu+Ggmuw7W8rtbS8srqWXs9sbG5t72R39+o6iBRlNRqIQDVdopngktWAg2DNUDHiu4I13OHluN54YErzQFZhFLKOT/qSe5wSMFY3m7upVq/wOW5zCd3YTu5jQx6MEhzfFeAI9yDpZvN20Z4IL4IzgzyaqdLNfrV7AY18JoEKonXLsUPoxEQBp4IlmXakWUjokPRZy6AkPtOdeHJLgg+N08NeoMyTgCfu74mY+FqPfNd0+gQGer42Nv+rtSLwzjoxl2EETNLpIi8SGAI8Dgb3uGIUxMgAoYqbv2I6IIpQMPFlTAjO/MmLUD8uOqVi6fYkX76YxZFGByiHCshBp6iMrlEF1RBFj+gZvaI368l6sd6tj2lryprN7KM/sj5/AEAimfM=</latexit>

                     MTTF =            R(t)dt
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      0
• When the failure rate is be assumed to be constant,
   – The decrease of reliability is memoryless
   – I.e., the age of a device does not inform time-to-failure
   – It’s a bad assumption, but the math is nicer!
```

![page 135 image](images/img-135-341.png)

![page 135 image](images/img-135-342.png)

## PDF Page 136

```
Reliability
• The disk subsystem is organized s.t. failure of one
  component results in failure of subsystem

• If components have independent reliability:
```

![page 136 image](images/img-136-343.png)

![page 136 image](images/img-136-344.png)

![page 136 image](images/img-136-345.png)

![page 136 image](images/img-136-346.png)

![page 136 image](images/img-136-347.png)

![page 136 image](images/img-136-348.png)

![page 136 image](images/img-136-349.png)

![page 136 image](images/img-136-350.png)

## PDF Page 137

```
Reliability
• If components have independent reliability and
  constant failure rates:

• In computer systems, neither of these assumptions
  hold in practice (but the math is nicer!)
```

![page 137 image](images/img-137-351.png)

![page 137 image](images/img-137-352.png)

![page 137 image](images/img-137-353.png)

![page 137 image](images/img-137-354.png)

![page 137 image](images/img-137-355.png)

![page 137 image](images/img-137-356.png)

![page 137 image](images/img-137-357.png)

![page 137 image](images/img-137-358.png)

## PDF Page 138

```
Quantifying Availability
• Mean Time To Repair (MTTR)
  – Service time (interruption)
• Mean Time Between Failures (MTBF)
  – MTBF = MTTF + MTTR
• Availability = MTTF / MTBF
```

![page 138 image](images/img-138-359.png)

![page 138 image](images/img-138-360.png)

![page 138 image](images/img-138-361.png)

## PDF Page 139

```
Next Time
• Measuring and summarizing performance
• Quantitative principles of computer design
```

![page 139 image](images/img-139-362.png)

![page 139 image](images/img-139-363.png)


# Lecture 3
_PDF pages 140–172._

## PDF Page 140

```
      ECSE 425 Lecture 3
Quantitative Principles of Design
          H&P Chapter 1

            © Brett H. Meyer
```

![page 140 image](images/img-140-364.png)

## PDF Page 141

```
This Time
• Quantifying performance
• Quantitative principles of computer design
```

![page 141 image](images/img-141-366.png)

![page 141 image](images/img-141-367.png)

## PDF Page 142

```
How should we measure performance?
• Well, it depends!
• Recall: bandwidth vs latency
• Example: Montreal to Paris
       Aircraft    Time              Speed              Passengers   P*MPH
                  (hours)            (mph)
       747             6.5                  610               470     286,700
       Concorde             3             1350                132     178,200

• Different applications call for different metrics
```

![page 142 image](images/img-142-368.png)

![page 142 image](images/img-142-369.png)

## PDF Page 143

```
       thegiventask.Inparticular,“XisntimesasfastasY”willmean
                                       ExecutiontimeY
Relative Performance                   ExecutiontimeX
                                                        ¼n

           Sinceexecutiontimeisthereciprocalofperformance,thefollowingrelation-
• “X is n times faster than Y”
       shipholds:
                                                1
                       ExecutiontimeY   PerformanceY   PerformanceX
                   n¼                 ¼               ¼
                       ExecutiontimeX         1         PerformanceY
                                          PerformanceX

• … the
     but   what       is  execution          time?
        Thephrase“thethroughputofXis1.3timesasfastasY”signiﬁesherethat
        numberoftaskscompletedperunittimeoncomputerXis1.3timesthenum-
       bercompletedonY.
           Unfortunately,timeisnotalwaysthemetricquotedincomparingtheperfor-
       manceofcomputers.Ourpositionisthattheonlyconsistentandreliablemeasure
       ofperformanceistheexecutiontimeofrealprograms,andthatallproposedal-
       ternativestotimeasthemetricortorealprogramsastheitemsmeasuredhave
       eventuallyledtomisleadingclaimsorevenmistakesincomputerdesign.
           Evenexecutiontimecanbedeﬁneddifferentlydependingonwhatwecount.
                                        © 2026 Brett H. Meyer           ECSE 425, W-26, Lecture 3
       Themoststraightforwarddeﬁnitionoftimeiscalledwall-clocktime,response              4

       time,orelapsedtime,whichisthelatencytocompleteatask,includingstorage
```

![page 143 image](images/img-143-370.png)

![page 143 image](images/img-143-371.png)

## PDF Page 144

```
Different measures of time
• Wall-clock time or response time is the best
  – Includes everything: compute, memory, storage, I/O, OS
    overhead, etc
  – But, it also might include interference
• CPU time is a good second choice
  – Time spent by the CPU on behalf of one task
  – Includes time executing user code, and supporting system
    code (directly related OS and I/O operations)
• Unix time returns wall-clock, CPU, and system time
```

![page 144 image](images/img-144-372.png)

![page 144 image](images/img-144-373.png)

## PDF Page 145

```
The execution time of what now?
• Benchmarks, or software the community thinks
  – Is interesting, or
  – Representative
• What do users
  care about?
  – Measure that
```

![page 145 image](images/img-145-374.png)

![page 145 image](images/img-145-375.png)

![page 145 image](images/img-145-376.png)

## PDF Page 146

```
Benchmarks
• Real applications are best
   – Whatever software your customer cares about most
• Kernels are okay
   – Small, key pieces of real program
• Toy applications are poor choices
   – Small (100-line) programs of interesting
   – E.g., Towers of Hanoi, quicksort, etc
• Synthetic benchmarks? Avoid them whenever possible
   – Fake programs that execute a representative mix of operations
   – Dhrystone (ca. 1984!) is still in use (it’s on ARM data sheets!)
```

![page 146 image](images/img-146-377.png)

![page 146 image](images/img-146-378.png)

## PDF Page 147

```
Benchmarks
• Benchmarking is challenging
  – Choosing real applications is challenging
  – The three other types can be manipulated to show a
    computer to be faster on them (à la VW)
  – Performance on one benchmark may be very
    different from others
• Solution: benchmark suites
  – Thematically organized collections of programs
```

![page 147 image](images/img-147-379.png)

![page 147 image](images/img-147-380.png)

## PDF Page 148

```
SPEC2017 CPU Benchmark Suite

       This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)
                                                                                                                                                                     Benchmark name by SPEC generation
© Elsevier 2025                                                                                                                           SPEC2017
                                                                                                                                                 
                                                                                                                                                        SPEC2006
                                                                                                                                                               
                                                                                                                                                                     SPEC2000 SPEC95
                                                                                                                                                                                    
                                                                                                                                                                                          SPEC92
                                                                                                                                                                                                
                                                                                                                                                                                                       SPEC89

                                                                         GNU C compiler                                                                                                                gcc
                                                                         Perl interpreter                                                                                        perl                  espresso
                                                                         Route planning                                                                               mcf                              li
                                                                         General data compression                                         XZ                          bzip2                compress    eqntott
                                                                         Discrete Event simulation - computer network                                  omnetpp        vortex     go        sc
                                                                         XML to HTML conversion via XSLT                                               xalancbmk      gzip       ijpeg
                                                                         Video compression                                                X264         h264ref        eon        m88ksim
                                                                         Artificial Intelligence: alpha-beta tree search (Chess)          deepsjeng    sjeng          twolf
                                                                         Artificial Intelligence: Monte Carlo tree search (Go)            leela        gobmk          vortex
                                                                         Artificial Intelligence: recursive solution generator (Sudoku)   exchange2    astar          vpr
                                                                                                                                                       hmmer          crafty
                                                                                                                                                       libquantum     parser
                                                                         Explosion modeling                                                            bwaves                                          fpppp
                                                                         Physics: relativity                                                           cactuBSSN                                       tomcatv
                                                                         Molecular dynamics                                                            namd                                            doduc

                                                                                                                                                                                                                         1.9 Measuring,Reporting,andSummarizingPerforma
                                                                         Ray tracing                                                                   povray                                          nasa7
                                                                         Fluid dynamics                                                                lbm                                             spice
                                                                         Weather forecasting                                                           wrf                                 swim        matrix300
                                                                         Biomedical imaging: optical tomography with finite elements      parest       gamess                    apsi      hydro2d
                                                                         3D rendering and animation                                       blender                                mgrid     su2cor
                                                                         Atmosphere modeling                                              cam4         milc           wupwise    applu     wave5
                                                                         Image manipulation                                                            zeusmp         apply      turb3d
                                                                                                                                          imagick
                                                                                                                                                       gromacs        galgel
                                                                         Molecular dynamics                                               nab
                                                                                                                                                       leslie3d       mesa
                                                                         Computational Electromagnetics                                   fotonik3d
                                                                                                                                                       dealII         art
                                                                         Regional ocean modeling                                          roms
                                                                                                                                                        soplex        equake
                                                                                                                                                        calculix      facerec
                                                                                                                                                        GemsFDTD      ammp
                                                                                                                                                                      lucas
                                                                                                                                                        tonto
                                                                                                                                                                      fma3d
                                                                                                                                                        sphinx3
                                                                                                                                                                      sixtrack

                                                                    Figure 1.19 SPEC2017 programs and the evolution of the SPEC benchmarks over time,with integer programs above the line and ﬂoating-
                                                                                                                           © 2026     Brett H. Meyer                                                                                                                        9
                                                                                                                                                   5 are written in C,4 in Cþþ,and 1 in Fortran.ECSE
                                                                                                                                                                                             425,      W-26, Lecture 3
                                                                    point programs below the line.Of the 10 SPEC2017 integer     programs,                                                    For the ﬂoating-point
                                                                                                                                                                                                                         
                                                                                                               
                                                                                               in Fortran, two                                                                                 
                                                                    programs,the split is three              in Cþþ,two in C,and six in mixed C,Cþþ,and Fortran.The ﬁgure shows all82 ofthe programs in the
                                                                                                                                                                                                       
                                                                    1989,1992,1995,2000,2006,and 2017 releases.gcc is the senior citizen of the group.Only three integer programs and three ﬂoating-point
                                                                                                                                                                                                        
```

![page 148 image](images/img-148-381.png)

![page 148 image](images/img-148-382.png)

## PDF Page 149

```
Summarizing Performance
• New problem: summarizing                        Application Computer A
                                                                (time)
                                                                                Computer B
                                                                                  (time)
  benchmark suite performance                     Program 1                 1              10
                                                  Program 2             1000              100
• In a single number:                             Total                 1001              110

  – A is 10x faster than B for Program 1
  – B is 10x faster than A for Program 2
  – Perf. B / Perf. A = Total A / Total B = 1001/110 = 9.1
• B is 9.1x faster than A if Program 1 and Program 2
  are run an equal number of times
            But is B a higher performance computer?
```

![page 149 image](images/img-149-383.png)

![page 149 image](images/img-149-384.png)

## PDF Page 150

```
Arithmetic Mean
• The arithmetic mean tracks with the total execution time
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    <latexit sha1_base64="G6YD0QnQfELiG9dYI7fWFJbXH+E=">AAACCnicbVDLSsNAFJ3UV62vqEs3o0VwVRKR6kYounFZwT6giWEynbRDZyZhZiKUkLUbf8WNC0Xc+gXu/BunbRbaeuDC4Zx7ufeeMGFUacf5tkpLyyura+X1ysbm1vaOvbvXVnEqMWnhmMWyGyJFGBWkpalmpJtIgnjISCccXU/8zgORisbiTo8T4nM0EDSiGGkjBfahF0mEMzfPRA49lfJ7EWT00s2hQjxhJKCBXXVqzhRwkbgFqYICzcD+8voxTjkRGjOkVM91Eu1nSGqKGckrXqpIgvAIDUjPUIE4UX42fSWHx0bpwyiWpoSGU/X3RIa4UmMemk6O9FDNexPxP6+X6ujCz6hIUk0Eni2KUgZ1DCe5wD6VBGs2NgRhSc2tEA+RyUab9ComBHf+5UXSPq259Vr99qzauCriKIMDcAROgAvOQQPcgCZoAQwewTN4BW/Wk/VivVsfs9aSVczsgz+wPn8AahKavA==</latexit>

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           n
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           !
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         1
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  samplei
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         n i=1
• If some programs have a much longer execution time than
  others, use weights to remove bias
                      <latexit sha1_base64="giZ9tnPhVfLbl2T9WXvWxeiZUAE=">AAACFHicbVDLSsNAFJ34rPUVdelmsAiCUBKRKohQcOOygn1AE8NkMmmHzkzCzEQpIR/hxl9x40IRty7c+TdOHwttPXDhcM693HtPmDKqtON8WwuLS8srq6W18vrG5ta2vbPbUkkmMWnihCWyEyJFGBWkqalmpJNKgnjISDscXI389j2RiibiVg9T4nPUEzSmGGkjBfaxF0uEc7fIRQE9lfE7EeT00i3gQ0Chh6NEQ4V4ykhAA7viVJ0x4Dxxp6QCpmgE9pcXJTjjRGjMkFJd10m1nyOpKWakKHuZIinCA9QjXUMF4kT5+fipAh4aJYJxIk0JDcfq74kccaWGPDSdHOm+mvVG4n9eN9PxuZ9TkWaaCDxZFGcM6gSOEoIRlQRrNjQEYUnNrRD3kUlJmxzLJgR39uV50jqpurVq7ea0Ur+YxlEC++AAHAEXnIE6uAYN0AQYPIJn8ArerCfrxXq3PiatC9Z0Zg/8gfX5A74knp4=</latexit>

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     n
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     !
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   1
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             wi · samplei
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   n i=1
• New problem: how are weights chosen?
```

![page 150 image](images/img-150-385.png)

![page 150 image](images/img-150-386.png)

## PDF Page 151

```
Normalized Ratios
•   SPEC publishes benchmarks results as SPECRatio
     – Relative to a reference computer; for SPEC2017, Sun UltraSPARC-IV+
     – Ratios capture relative performance even when execution times vary widely

                                  #+,-.'()/ '(1,!"#"!"$%"
                      !"#$%&'() =
                                     #+,-.'()/ '(1,&

•   If the SPECRatio of A on a benchmark is 1.25 times higher than B then,

                            !"#$%&'()& #+,-.'()/ '(1,'
                     1.25 =           =
                            !"#$%&'()' #+,-.'()/ '(1,&
```

![page 151 image](images/img-151-387.png)

![page 151 image](images/img-151-388.png)

## PDF Page 152

```
Normalized Ratios
• This works for single benchmarks
• What to do if we have a benchmark suite?
• Assume:
  – Computers A, B and a reference R
  – A suite of 2 programs (i = 1, 2)
                   "($)!
  – !"#$%&'() +! = "(&)
                       !
                          "($)" "($)#
  – Arithmetic mean (A) = "(&) + "(&)
                              "      #
```

![page 152 image](images/img-152-389.png)

![page 152 image](images/img-152-390.png)

## PDF Page 153

```
Normalized Ratios
• Can we use arithmetic mean to compare A to B?
                          !(#)! !(#)"
  – Arithmetic mean (A) =      +
                          !(%)! !(%)"
  – The resulting ratio of arithmetic means is
                    !(#)& !(#)'
                            +
                    !(%)& !(%)'
                    !(#)& !(#)'
                            +
                    !(&)& !(&)'
       We have the same problem as before: bias, weighting, etc
```

![page 153 image](images/img-153-391.png)

![page 153 image](images/img-153-392.png)

## PDF Page 154

```
Geometric Mean (GM)
• Ratios must be averaged geometrically:
                                                  )
                                            $
            -.)/.'0(1 /.&2 =                    3 4&/56.!
                                                 !'(

• In the case of SPEC, samplei is SPECRatioi
• Two important properties of GM:
   – The mean of the ratios = the ratio of the means
   – The choice of reference machine is irrelevant
      GM is the only correct mean when averaging normalized results!
```

![page 154 image](images/img-154-393.png)

![page 154 image](images/img-154-394.png)

## PDF Page 155

```
Normalized Ratios
• Use the geometric mean to compare A to B
                               !(#)! !(#)"
  – Geometric mean (A) =            ⋅
                               !(%)! !(%)"
  – The ratio of geometric means is
           !(#)& !(#)'
                   ⋅          !(&)& !(&)'
           !(%)& !(%)'
                          =         ⋅
           !(#)& !(#)'        !(%)& !(%)'
                   ⋅
           !(&)& !(&)'
```

![page 155 image](images/img-155-395.png)

![page 155 image](images/img-155-396.png)

## PDF Page 156

```
Normalized Ratios
• Now, back to our example
         !(#)! !(#)"                     10 100
              ⋅      =                     ⋅     =1
         !(%)! !(%)"                      1 1000
• Computers A and B have the same performance
  – Under the assumption that                  Application Computer A        Computer B
    each application is equally                Program 1
                                                             (time)
                                                                         1
                                                                               (time)
                                                                                        10
    important                                  Program 2             1000              100
                                               Total                 1001              110
```

![page 156 image](images/img-156-397.png)

![page 156 image](images/img-156-398.png)

## PDF Page 157

```
Quantitative Principles of Design
• Take advantage of parallelism
• Take advantage of locality
• Make the common case fast
```

![page 157 image](images/img-157-399.png)

![page 157 image](images/img-157-400.png)

## PDF Page 158

```
Exploit parallelism at all levels of design
• Improve performance by performing many tasks
  simultaneously
• Hardware-level: multiple memory banks
   – Set-associative caches search in parallel
• Instruction-level: pipelining and ILP exploitation
   – Overlapping instruction execution stages
• Thread- and data-level: multiprocessors
   – Dividing the workload among multiple processors
```

![page 158 image](images/img-158-401.png)

![page 158 image](images/img-158-402.png)

## PDF Page 159

```
Exploit parallelism at all levels of design
• What are the trade-offs? Is parallelism “free?”
```

![page 159 image](images/img-159-403.png)

![page 159 image](images/img-159-404.png)

## PDF Page 160

```
Locality

                                                   [ Source EETimes ]
```

![page 160 image](images/img-160-405.png)

![page 160 image](images/img-160-406.png)

![page 160 image](images/img-160-407.png)

![page 160 image](images/img-160-408.png)

## PDF Page 161

```
Exploit spatial and temporal locality
• Spatial locality
   – When address X is accessed, it’s likely that addresses
     near X will be accessed soon
• Temporal locality
   – When address X is accessed, it’s likely address X will
     be accessed again (soon)
• Exploiting locality
   – Take advantage of access pattern regularity
```

![page 161 image](images/img-161-409.png)

![page 161 image](images/img-161-410.png)

## PDF Page 162

```
Exploit spatial and temporal locality
void matmul(float dst[3], float matrix[3][3], float vector[3]) {
    int r;
    int c;
    float d;
    for (r=0;r<3;r++) {
        d = 0;
        for (c=0;c<3;c++) {
             d = d + matrix[r][c] * vector[c];
        }
        dst[r] = d;
    }
}
```

![page 162 image](images/img-162-411.png)

![page 162 image](images/img-162-412.png)

## PDF Page 163

```
Exploit spatial and temporal locality
                                                                    • Where can we exploit
matmul:
     li     t0, 0           # Initialize r
     li     t3, 3           # To check if we’re done

                                                                      instruction locality?
top:
     bge    t0, t3, done    # break when we are done
     mv     s2, zero        # Set d = 0
     li     t1, 0           # Initialize c
mac:
     bge    t1, t3, reset
                                                                           – Spatial?
                                                                           – Temporal?
     lw     s3, 0(a1)     # s3 = matrix[r][c]
     lw     s4, 0(a2)     # s4 = vec[c]
     mul    s5, s3, s4    # s5 = matrix[r][c] * vec[c]

                                                                    • Where can we exploit
     add    s2, s2, s5    # d = d + s5
     addi   t1, t1, 1     # increment r
     addi   a1, a1, 4     # Move to the next matrix value

                                                                      data locality?
     addi   a2, a2, 4     # Move to the next vector value
     j      mac
reset:
     addi   a2, a2, -12    # reset c
     sw
     addi
            s2, 0(a0)
            t0, t0, 1
                           # save dst[r] = d
                           # reset r
                                                                           – Spatial?
                                                                           – Temporal?
     addi   a0, a0, 4      # Move to next destination
     j      top
done:
     ret
```

![page 163 image](images/img-163-413.png)

![page 163 image](images/img-163-414.png)

## PDF Page 164

```
Make the common case fast
• Focus optimization effort on the common case
• E.g., fetch and decode vs. multiplication
  – Fetch and decode are performed on every instruction
  – Multiply instructions occur only occasionally
• Small improvements in the common case trump
  massive improvements in uncommon cases
• The common case is often simpler
  – E.g., overflow is rare when adding two numbers, so
    optimize the more common case of no overflow
```

![page 164 image](images/img-164-415.png)

![page 164 image](images/img-164-416.png)

## PDF Page 165

```
Amdahl’s Law
• When optimizing a fraction of total execution with an
  improvement, what is the resulting speedup?
   – F is the fraction of computation affected by the improvement
   – This fraction is sped up by factor S
            Execution timeold

                            1–F                           F
            Execution timenew

                            1–F                     F/S

                           '(#)%*+,- *+/#!"#     1
                 !"##$%" =                   =
                           '(#)%*+,- *+/#$%&        2
                                               1−2 +!
```

![page 165 image](images/img-165-417.png)

![page 165 image](images/img-165-418.png)

## PDF Page 166

```
Amdahl’s Law
• Suppose to optimize F by dividing its
  computation across multiple processors
• What is the best overall speedup we can
  achieve?
  – I.e., if F can be perfectly parallelized
```

![page 166 image](images/img-166-419.png)

![page 166 image](images/img-166-420.png)

## PDF Page 167

```
Amdahl’s Law: the Limits of Parallelism

        [Credit: Daniel, wikipedia.com]
```

![page 167 image](images/img-167-421.png)

![page 167 image](images/img-167-422.png)

![page 167 image](images/img-167-423.png)

## PDF Page 168

```
Processor Performance Equation
                         (/8'9.-'()/8 -=)-> -?-=,8 8,-)/@8
              $"6 7(1, =             <            <
                           :9);9&1     (/8'9.-'()/ -=)-> -?-=,
                                     IC                   CPI       CT

•   Instruction count (IC): how many instructions execute over the course of
    program execution
     – This is a function of compiler technology and the ISA
     – This is not the same as code size
•   Clock cycles per instruction (CPI): how many cycles are required to execute an
    instruction
     – This is a function of the ISA and organization
•   Clock cycle time (CT): clock cycle length in seconds
     – This is a function of organization and (manufacturing) technology
```

![page 168 image](images/img-168-425.png)

![page 168 image](images/img-168-426.png)

## PDF Page 169

```
Ex: IC and CPI by Instruction Class
• Exercise: calculate processor CPI given
  – Instruction class CPI
  – Instruction class frequency
                   Operation Freq (%) CPIi Term
                  ALU              50 5      2.5
                  Load             20 4      0.8
                  Store            10 5      0.5
                  Branch           20 2      0.4

                        © 2026 Brett H. Meyer   ECSE 425, W-26,
                                                             30Lecture 3   30
```

![page 169 image](images/img-169-427.png)

![page 169 image](images/img-169-428.png)

## PDF Page 170

```
Ex: IC and CPI by Instruction Class

                   $                                Operation Freq (%) CPIi Term
   45,)6 )7)5#8 = 9 :4' ; 4<:'                     ALU              50 5      2.5
                  '()
                   $                               Load             20 4      0.8
                   :4'
           4<: = 9     ; 4<:'                      Store            10 5      0.5
                   :4
                  '()                              Branch           20 2      0.4
```

![page 170 image](images/img-170-429.png)

![page 170 image](images/img-170-430.png)

## PDF Page 171

```
Ex: Processor Performance Equation
• Assume
  – Frequency of FP operations = 25%
     • Frequency of FSQRT = 2%
  – Average CPI of FP operations = 4
     • CPI of FSQRT = 20
  – Average CPI of other instructions = 1.33
• Two possible enhancements:
  – Decrease the CPI of FPSQR from 20 to 2
  – Decrease the average CPI of all FP to 2.5
• Which enhancement is better?
```

![page 171 image](images/img-171-431.png)

![page 171 image](images/img-171-432.png)

## PDF Page 172

```
Next Time
• Caches
```

![page 172 image](images/img-172-433.png)

![page 172 image](images/img-172-434.png)


# Lecture 4
_PDF pages 173–227._

## PDF Page 173

```
ECSE 425 Lecture 4
     Caching
H&P Appendix B.1-B.2

     © Brett H. Meyer
```

![page 173 image](images/img-173-435.png)

## PDF Page 174

```
This Time
• Caching basics
• CPU performance with caches
• Four memory hierarchy questions
  – Where can a block be placed in a cache?
  – How is a block found in a cache?
  – Which block should be replaced on a cache miss?
  – What happens on a write?
```

![page 174 image](images/img-174-437.png)

![page 174 image](images/img-174-438.png)

## PDF Page 175

```
Unlimited Amounts of Fast Memory?

     “Ideally one would desire an indefinitely large memory capacity
     such that any particular…word would be immediately
     available…We are…forced to recognize the possibility of
     constructing a hierarchy of memories, each of which has greater
     capacity than the preceding but which is less quickly accessible.”

                               A. W. Burks, H. H. Goldstine, and J. von Neumann, 1946
```

![page 175 image](images/img-175-439.png)

![page 175 image](images/img-175-440.png)

## PDF Page 176

```
      The Memory Performance Gap
6 ■ ChapterTwoMemoryHierarchyDesign

                                                                                           © Elsevier 2025
                     100,000

                      10,000

       Performance
                       1000
                                               Processor
                        100

                         10
                                                    Memory

                          1
                          1980   1985   1990        1995     2000    2005       2010      2015         2020
                                                             Year

gure2.2Startingwith1980performanceasabaseline,thegapinperformance,measuredasthedifference
etimebetweenprocessormemoryrequests(for  asingle
                                             © 2026 Brett H.processor
                                                            Meyer    orcore)andthe
                                                                                ECSE   latency
                                                                                     425,         ofa4DRAM
                                                                                          W-26, Lecture    4 acce
plottedovertime.Inmid-2017,AMD,IntelandNVIDIAallannouncedchipsetsusingversionsofHBM(Hi
```

![page 176 image](images/img-176-441.png)

![page 176 image](images/img-176-442.png)

## PDF Page 177

```
Recall the principle of locality
• Any given memory access gives you information
  about the next likely sequence of accesses
• Spatial locality
  – When address X is accessed, it’s likely that addresses near
    X will be accessed soon (e.g., code, data structures)
• Temporal locality
  – When address X is accessed, it’s likely address X will be
    accessed again, soon (e.g., code, data structures)
```

![page 177 image](images/img-177-443.png)

![page 177 image](images/img-177-444.png)

## PDF Page 178

```
Exploit locality with memory hierarchy
• Problem: fast memory is expensive!
• Solution: hierarchy of memory
  – Organized into levels
  – Each level is progressively bigger, but also slower
• This works because of locality
  – We amortize the latency of an access to main
    memory by accessing cached data* many times
            Remember: instructions are data, too!
```

![page 178 image](images/img-178-445.png)

![page 178 image](images/img-178-446.png)

## PDF Page 179

```
                                                                                                   2.1 Introduction ■ 95                                           c             c
                                                                                                                                                                                                       Memory                    Storage
                                                                                                                                                Registers
                                                                                                                                                                      h             h
                                                                                                                                                                      e             e
                                                                                                                                                                                                                                   Flash

           Hierarchies are built for purpose
                                                                                                                                                                                                                                  memory
                                       L1          L2                                                                                            Register        Level 1       Level 2                 Memory
                                                                                                                                                                                                                                 reference
                                       C           C      Memory                                                                                reference         Cache        Cache                reference
                      CPU              a           a       bus                                                                                                  reference     reference
                                                                       Memory                    Storage
                   Registers            c           c
                                                                                                                                        Size: 1000 bytes         0 KB         256 KB                     4-8GB                   32-128GB
                                       h           h
                                                                                                                                        Speed: 300 ps            1 ns         5-10 ns                  50–100 ns                 25–50 us
                                       e           e
                                                                                                   Flash
                    Register         Level 1     Level 2              Memory
                                                                                                  memory                     (A)                                Memory hierarchy for a personal mobile device
                   reference          Cache      Cache             reference
                                                                                                 reference                                                                                                                          © Elsevier 2025
                                    reference   reference
           Size: 1000 bytes          0 KB       256 KB                   4-8GB                   32-128GB                                                          L1            L2            L3
           Speed: 300 ps             1 ns       5-10 ns                50–100 ns                 25–50 us                                                        C             C             C        Memory
                                                                                                                                                  CPU              a             a             a         bus
                                                                                                                                                                                                                     Memory                        Storage
 (A)                                Memory hierarchy for a personal mobile device                                                               Registers           c             c             c
                                                                                                                                                                   h             h             h
                                                                                                   2.1 Introduction ■ 95                                        e             e             e
                                                                                                                                                                                                                                                    Flash
                                                                                                                                                                                                                                                   memory
                                       L1           L2          L3                                                                               Register        Level 1       Level 2       Level 3                  Memory
                                                                                                                                                                                                                                                  reference
                                       C            C           C     Memory                                                                    reference         Cache        Cache        Cache                 reference
                     CPU                a            a          a      bus                                                                                      reference     reference     reference
                                       L1           L2                                Memory                      Storage
                   Registers            c            c           c
                                       Ch           Ch   Memory h                                                            Laptop    Size:     2000 bytes     32-64 KB       0.5-1 MB      4-8 MB                 16-64 GB                       0.5-2 TB
                     CPU               ae           ae    bus e                                                                        Speed:      200 ps        1 ns           3–8 ns      10-15 ns                50–100 ns                    50-100 uS
                                                                     Memory                      Storage            Flash
                   Registers            c            c
                                       h            h                                                              memory Desktop Size:         4000 bytes      64-128 KB      0.5-1 MB     16-64 MB                16-128 GB                      0.5-4 TB
                    Register        Level 1      Level 2     Level 3                  Memory                                      Speed:          200 ps         1 ns          3–10 ns      10–20 ns              50–100 ns                    50-100 uS
                                       e            e                                                             reference
                   reference         Cache       Cache      Cache                 reference     Flash
                   Register
                                   reference
                                    Level 1
                                                reference
                                                 Level 2
                                                            reference
                                                                     Memory
                                                                                                  memory                     (B)                                            Memory hierarchy for a laptop or a desktop
                                                                                                 reference
  Laptop   Size:  reference
                    2000 bytes       Cache
                                    32-64 KB      Cache
                                                 0.5-1 MB    4-8 MBreference        16-64 GB                      0.5-2 TB
           Speed:     200 ps       reference
                                     1 ns       reference
                                                   3–8 ns   10-15 ns                50–100 ns                   50-100 uS
 Desktop Size: 1000 bytes
                 4000 bytes          0  KB KB 256
                                    64-128        KBMB
                                               0.5-1         16-64 MB 4-8GB         16-128 GB 32-128GB            0.5-4 TB                                       L1            L2            L3
                                                                                                                                                                 C             C             C        Memory                                        Disk storage
         Speed: 300  psps
                   200               11 ns
                                        ns    5-10
                                               3–10nsns      10–20 ns50–100 ns    50–100 ns 25–50 us        50-100 uS
                                                                                                                                               CPU               a             a             a         bus                        I/O bus
                                                                                                                                                                                                                    Memory
 (B)
 (A)                                        Memory hierarchy
                                    Memory hierarchy           for a mobile
                                                     for a personal  laptop or a desktop
                                                                            device                                                           Registers            c             c             c
                                                                                                                                                                 h             h             h
                                                                                                                                                                 e             e             e                                                      Flash storage

                                     L1L1        L2L2         L3L3                                                                            Register         Level 1       Level 2       Level 3                  Memory
                                     CC          CC           C C Memory                                           Disk storage
                                                                   Memory                                                                    reference          Cache         Cache         Cache                  reference                   Disk       Flash
                   CPU               aa          aa           a a  bus                            I/O bus                                                                                                                                    memory      memory
                     CPU                                             bus            Memory                                                                    reference     reference     reference
                                      c c         c c          c c                   Memory                       Storage                                                                                                                   reference   reference
                 Registers
                  Registers
                                     hh          hh           h h                                                                     Size:  4000 bytes        64-128 KB 1-2 MB          32-128MB                64-512 GB
                                                                                                                                                                                                                                            32-128 TB 4-128 TB
                                     ee          ee           e e                                                   Flash storage     Speed:   200 ps           1 ns     3–10 ns          10–20 ns               50–100 ns
                                                                                                                    Flash                                                                                                                   5–10 ms 100-200 us
                                                           Level 3 3                                               memory                                                     Memory hierarchy for server
                  Register
                    Register       Level 11
                                     Level     Level 22
                                                 Level       Level                  Memory
                                                                                      Memory
                                                                                                              Diskreference
                                                                                                                            (C)
                                                                                                                         Flash
                 reference
                   reference        Cache
                                      Cache CacheCache    Cache
                                                              Cache               reference
                                                                                     reference
                                                                                                             memory     memory
                                  reference     reference reference
                                    reference reference     reference                                                    Figure2.1Thelevelsinatypicalmemoryhierarchyinapersonalmobiledevice(PMD),suchasacellphoneor
                                                                                                            reference reference
           Size: 4000
  Laptop Size:        bytes
                    2000  bytes    64-128 KB 1-2
                                    32-64 KB     MBMB 32-128MB
                                               0.5-1        4-8 MB                 64-512
                                                                                     16-64GB
                                                                                           GB                            tablet
                                                                                                                   0.5-2 TB
                                                                                                            32-128 TB   4-128 TB(A),inalaptopordesktopcomputer(B),andinaserver(C).Aswemovefartherawayfromtheprocessor,
         Speed:
           Speed: 200 ps
                      200 ps        11ns
                                       ns    3–10  nsns 10–
                                                 3–8         20 nsns
                                                           10-15                   50
                                                                                     –100
                                                                                     50  nsns
                                                                                       –100                       50-100  uS
                                                                                                                         the us                                                                                                    9
                                                                                                                              memoryinthelevelbelowbecomesslowerandlarger.Notethatthetimeunitschangebyafactorof10 from
                                                                                                            5–10 ms 100-200
 Desktop Size:      4000 bytes      64-128 KB Memory
                                              0.5-1 MBhierarchy
                                                         16-64 MB                   16-128 GB                           picosecondstomillisecondsinthecaseofmagneticdisksandthatthesizeunitschangebyafactorof1010from
                                                                                                                 0.5-4 TB
 (C)     Speed:       200 ps         1 ns      3–10 ns
                                                                 for server
                                                         10–20 ns                 50–100 ns                  ©   2026
                                                                                                                50-100  uS  BrettofH.
                                                                                                                       thousands      Meyer
                                                                                                                                    bytes                                         ECSE 425, W-26,
                                                                                                                                          totensofterabytes.Ifweweretoaddwarehouse-sized       Lecture
                                                                                                                                                                                                  computers,                7servers,
                                                                                                                                                                                                                     4 tojust
                                                                                                                                                                                                             asopposed
 (B) 2.1Thelevelsinatypicalmemory
 gure                                   hierarchy
                                       Memory        inapersonal
                                                 hierarchy           mobile
                                                           for a laptop                                the
                                                                              device(PMD),suchasacell
                                                                        or a desktop                        capacity
                                                                                                           phone orscalewouldincreasebythreetosixordersofmagnitude.Solid-statedrives(SSDs)composedofFlash
                                                                                                       are used
                                                                                                                exclusively
ablet(A),inalaptopordesktopcomputer(B),andinaserver(C).Aswemovefartherawayfromtheprocessor,           inPMDsandheavilyinbothlaptopsanddesktops.Inmanydesktopstheprimarystoragesystem
```

![page 179 image](images/img-179-447.png)

![page 179 image](images/img-179-448.png)

## PDF Page 180

```
Each level is has unique capabilities                                                 B.1 Introduction ■ B-3

                                                                                                      © Elsevier 2025

FigureB.1Thetypicallevelsinthehierarchyslowdownandgetlargeraswemoveawayfromtheprocessor
foralargeworkstationorsmallserver.Embeddedcomputersmighthavenodiskstorageandmuchsmaller
memoriesandcaches.Increasingly,FLASHisreplacingmagneticdisks,atleastforﬁrstlevelﬁlestorage.Theaccess
timesincreaseaswemovetolowerlevelsofthehierarchy,whichmakesitfeasibletomanagethetransferless

responsively.Theimplementationtechnologyshowsthetypicaltechnologyusedforthesefunctions.Theaccess
```

![page 180 image](images/img-180-449.png)

![page 180 image](images/img-180-450.png)

## PDF Page 181

```
Caching Basics
• CPU requests an operation on a memory address
  – I.e., an instruction fetch, or load or store instruction
• If the address is found in a cache: hit!
  – The requested operation is performed
  – E.g., data is returned on fetch or load
  – E.g., data is written to cache on a store, and possibly
    forwarded to the next level, too
```

![page 181 image](images/img-181-451.png)

![page 181 image](images/img-181-452.png)

## PDF Page 182

```
Caching Basics
• If the address is not found in a cache: miss!
  – The request is forwarded to the next level
  – E.g., with one level of cache, on a fetch or load, data
    is retrieved from main memory
  – E.g., with one level of cache, on a store, data is
    retrieved from, or written in main memory
  – Data in the cache might be replaced, too
```

![page 182 image](images/img-182-453.png)

![page 182 image](images/img-182-454.png)

## PDF Page 183

```
CPU Performance with Caches
• In-order CPU: CPU stalls on cache miss
  – E.g., Cortex-A7: 8-stage pipeline, 1.5 DMIPS/MHz
  – Store buffer supports non-blocking writes to memory
• Out-of-order CPU: other instructions may
  proceed, hiding some latency
  – E.g., Cortex-A9: 8-stage pipeline, 8.5 DMIPS/MHz
  – Load/Store Queue preserves dependencies
```

![page 183 image](images/img-183-455.png)

![page 183 image](images/img-183-456.png)

## PDF Page 184

```
CPU Performance with Caches
• For now, assume an in-order CPU where all
  misses stall execution
     !"# %&'( = *! ⋅ !"* + -('./0 12344 5054(1 ⋅ !%
     -('./0 12344 5054(1
       = 67'8(/ .9 '&11(1 ⋅ -&11 :(;3420
                 !"##$#
        = *! ⋅             ⋅ -&11 :(;3420
               %&#'()*'"+&
               -('./0 355(11(1
        = *! ⋅                 ⋅ -&11 /32( ⋅ -&11 :(;3420
                 *;12/752&.;
```

![page 184 image](images/img-184-457.png)

![page 184 image](images/img-184-458.png)

## PDF Page 185

```
Miss Rate
• What is a cache’s miss rate?
   – One of two* important metrics in cache design
   – The average number of misses per cache access
   – Different from misses per instruction
• Measure it using a cache simulator
   – Generate an address trace—the sequence of memory
     addressed accessed—using a performance simulator
   – Cache simulator determines which accesses hit, miss
• Measure it with performance counters
   – Processors count the number of misses (and other things, too)
```

![page 185 image](images/img-185-459.png)

![page 185 image](images/img-185-460.png)

## PDF Page 186

```
Read Misses vs Write Misses
• Miss rate and miss penalty are often different for
  reads and writes
   – Reads and writes follow different patterns
   – Writes and write misses have different implications
     than reads for cache behavior and access latency
                           !"#$%& *,,"(("(
!"#$%& ()*++ ,&,+"( = ./ ⋅                    ⋅ !3(( %*)" ⋅ !3(( 4"1*+)&
                              .1()%2,)3$1
                           5"*6 *,,"(("(
                    = ./ ⋅                ⋅ 5"*6 #3(( %*)" ⋅ 5"*6 #3(( 4"1*+)&
                            .1()%2,)3$1
                           8%3)" *,,"(("(
                    + ./ ⋅                 ⋅ 8%3)" #3(( %*)" ⋅ 8%3)" #3(( 4"1*+)&
                            .1()%2,)3$1
```

![page 186 image](images/img-186-461.png)

![page 186 image](images/img-186-462.png)

## PDF Page 187

```
CPU Performance Example
• Assume
  • CPI = 1 when all memory accesses hit in cache
  • 50% of instructions are loads and stores
  • Miss penalty of 25 cycles
  • Miss rate of 2%
• How much faster would the CPU be if there were
  no misses?
```

![page 187 image](images/img-187-463.png)

![page 187 image](images/img-187-464.png)

## PDF Page 188

```
Four Memory Hierarchy Questions
Main memory is divided into blocks each consisting of
several data elements (i.e., bytes)
1. Block placement
   – Where can a block be placed in a cache?
2. Block identification
   – How is a block found in a cache?
3. Block replacement
   – Which block should be replaced on a cache miss?
4. Write strategy
   – What happens on a write?
```

![page 188 image](images/img-188-465.png)

![page 188 image](images/img-188-466.png)

## PDF Page 189

```
             associative.Asetisagroupofblocksinthecache.Ablockisﬁrstmapped
             ontoaset,andthentheblockcanbeplacedanywherewithinthatset.The
            Theanswerstothesequestionshelpusunderstandthedifferenttrade-offsof
             setisusuallychosenbybitselection;thatis,

Q1: Direct Mapped Caches
            memoriesatdifferentlevelsofahierarchy;hence,weaskthesefourquestions                                        B.1 Introduction ■ B-7
            oneveryexample.
                      (Blockaddress)MOD(Numberofsetsincache)

            Q1:Where CanaBlockbePlacedinaCache?             Q1:Wherecanablockbeplacedintheupperlevel?(blockplacement)
             Iftherearenblocksinaset,thecacheplacementiscalledn-wayset
              associative.                                                   Q2:Howisablockfoundifitisintheupperlevel?(blockidentiﬁcation)
            FigureB.2showsthattherestrictionsonwhereablockisplacedcreatethreecat-

• Direct mapped cache, or 1-way set-associative
            egories
          The rangeofcacheorganization:
                      ofcachesfromdirectmappedtofullyassociativeisreallyacontinuum
                                                                             Q3:Whichblockshouldbereplacedonamiss?(blockreplacement)
          oflevelsofsetassociativity.Directmappedissimplyone-waysetassociative,
          andafullyassociativecachewithm
                                                                             Q4:Whathappensonawrite?(writestrategy)
                                                  blockscouldbecalled“m-wayset  associa-
                        Fully associative:         Direct mapped:           Set associative:

  – Each block can only appear in one place in the cache
          tive.”Equivalently,directmappedcanbethoughtofashavingmsets,andfully
                        block 12 can go            block 12 can go          block 12 can go
                                                                         Theanswerstothesequestionshelpusunderstandthedifferenttrade-offsof
                        anywhere
          associativeashavingoneset.            only into block 4        anywhere in set 0
                                                    (12 MOD 8)            memoriesatdifferentlevelsofahierarchy;hence,weaskthesefourquestions
                                                                              (12 MOD 4)
              Thevastmajorityofprocessorcachestodayaredirectmapped,two-wayset
                                                                          oneveryexample.
          associative,orfour-waysetassociative,forreasonswewillseeshortly.
                Block 01234567
     • Block     frame         address              mod # blocks        in   cache
                                            Block 01234567      Block 01234567
                  no.                         no.                           no.
                                                        Q1:WhereCanaBlockbePlacedinaCache?
        Q2:HowIsaBlockFoundIfItIsintheCache?

  – m block cache capacity → m sets
            Cache                                                         FigureB.2showsthattherestrictionsonwhereablockisplacedcreatethreecat-
          Cacheshaveanaddresstagoneachblockframethatgivesthe    blockaddress.
                                                                          egories           The
                                                                                   ofcacheorganization:
          tagofeverycacheblockthatmightcontainthedesiredinformationischeckedto
          seeifitmatchestheblockaddressfromtheprocessor.Asarule,allpossibletags
                                                                                      Fully associative:        Direct mapped:           Set associative:
          aresearchedinparallelbecausespeediscritical.                   Set Set Set Set
                                                                                      block 12 can go           block 12 can go          block 12 can go
                                                                                 0 1 2 3
              Theremustbeawaytoknowthatacacheblockdoesnothavevalidinfor-
                                                                                      anywhere                   only into block 4        anywhere in set 0
                       Block frame address
          mation.Themostcommonprocedureistoaddavalidbittothetagtosaywhether                     (12 MOD   8)              (12 MOD 4)
               Block                       1111111111222222 2 22233
          ornotthisentrycontainsavalidaddress.Ifthebitisnotset,therecannotbea
                                                                              Block 01234567
                   no. 012345678901234 56789012345678901                    Block 01234567     Block 01234567
          matchonthisaddress.                                                 no.                         no.                       no.
              Beforeproceedingtothenextquestion,let’sexploretherelationshipofapro-
          cessoraddresstothecache.FigureB.3showshowanaddressisdivided.Theﬁrst
            Memory                                                        Cache
          divisionisbetweentheblockaddressandtheblockoffset.Theblockframe
          addresscanbefurtherdividedintothetagﬁeldandtheindexﬁeld.Theblock

                                                                                                                                                Set Set Set Set
            FigureB.2Thisexamplecachehaseightblockframesandmemoryhas32blocks.                                                             0 1 2 3
                                           Block address                           Block
            Thethreeoptionsforcaches   areshown   lefttoright.Infullyassociative, block 12 from
                                      Tag                          Index           offset       Block frame address                                  © Elsevier 2025
            thelowerlevelcangointoanyoftheeightblockframesofthecache.Withdirect
                                                                                       Block                         1111111111222222 2 22233
            mapped,block12canonlybeplacedintoblock    ©frame
                                                                    20264(12  modulo
                                                                            Brett         8).
                                                                                           no.Setassociative,
                                                                                    H. Meyer
          FigureB.3Thethreeportionsofanaddressinasetassociativeordirect-mapped     012345678901234 ECSE  425, W-26, Lecture 4
                                                                                                                               56789012345678901  17
            which has some ofboth features,allows  the block tobe placed anywhere
          cache.Thetagisusedtocheckalltheblocksintheset,andtheindexisusedto    inset0 (12
            modulo
          select    4).With
                 theset.    twoblocks
                          Theblockoffsetperset,
                                           isthe  thismeans
                                                  address        block
                                                            ofthe      12can
                                                                     desireddatabeplaced
                                                                                   within    either
                                                                                           the       in
                                                                                                block.  block
                                                                                                        Fully
```

![page 189 image](images/img-189-467.png)

![page 189 image](images/img-189-468.png)

## PDF Page 190

```
         associative.Asetisagroupofblocksinthecache.Ablockisﬁrstmapped
         ontoaset,andthentheblockcanbeplacedanywherewithinthatset.The
        Theanswerstothesequestionshelpusunderstandthedifferenttrade-offsof
         setisusuallychosenbybitselection;thatis,

Q1: Set Associative Caches
        memoriesatdifferentlevelsofahierarchy;hence,weaskthesefourquestions          B.1 Introduction ■ B-7
        oneveryexample.
                  (Blockaddress)MOD(Numberofsetsincache)

         Q1:Where CanaBlockbePlaced  inaCache? blockbeplacedintheupperlevel?(blockplacement)
                                          Q1:Wherecana
          Iftherearenblocksinaset,thecacheplacementiscalledn-wayset
           associative.                        Q2:Howisablockfoundifitisin    theupperlevel?(blockidentiﬁcation)
         FigureB.2showsthattherestrictionsonwhereablock    isplacedcreatethreecat-

• n-way set associative, m > n > 1
         egories
       The rangeofcacheorganization:
                   ofcachesfromdirectmappedtofully   associativeisreallya
                                               Q3:Whichblockshouldbe           continuum
                                                                               replacedona
       oflevelsofsetassociativity.Directmappedissimplyone-waysetassociative,
       andafullyassociativecachewithm
                                               Q4:Whathappensonawrite?(writestrategy)
                                               blockscouldbecalled“m-wayset     associa-
                                                                                               miss?(blockreplacement)

                     Fully associative:         Direct mapped:              Set associative:

• Block frame address mod # sets in cache
       tive.”Equivalently,directmappedcanbethoughtofashavingmsets,andfully
                     block 12 can go            block 12 can go             block 12 can go
                                            Theanswerstothesequestionshelpusunderstandthedifferenttrade-offsof
                     anywhere
       associativeashavingoneset.            only into block 4           anywhere in set 0
                                            memoriesatdifferentlevelsofahierarchy;hence,weaskthesefourquestions
                                                 (12 MOD 8)                   (12 MOD 4)
           Thevastmajorityofprocessorcachestodayaredirectmapped,two-wayset
                                            oneveryexample.
       associative,orfour-waysetassociative,forreasonswewillseeshortly.
             Block 01234567       Block 01234567        Block 01234567

  – The block can be placed anywhere in that set
              no.                         no.                          no.
                                      Q1:WhereCanaBlockbePlacedinaCache?
       Q2:HowIsaBlockFoundIfItIsintheCache?
         Cache                            FigureB.2showsthattherestrictionsonwhereablockisplacedcreatethreecat-
       Cacheshaveanaddresstagoneach  blockofcacheorganization:
                                                   framethatgivestheblockaddress.The
  – n blocks in a set → n-way set associative
                                          egories
       tagofeverycacheblockthatmightcontainthedesiredinformationischeckedto
       seeifitmatchestheblockaddressfromtheprocessor.Asarule,allpossibletags
                                                      Fully associative:         Direct mapped:           Set associative:
       aresearchedinparallelbecausespeediscritical.
                                                      block 12 can go
                                                                            Set Set Set Set
                                                                                  block 12 can go          block 12 can go
                                                                              0 1 2 3
           Theremustbeawaytoknowthatacacheblockdoesnothavevalidinfor-
                                                      anywhere                    only into block 4        anywhere in set 0
                    Block frame address
       mation.Themostcommonprocedureistoaddavalidbittothetagtosaywhether
                                                                                  (12 MOD   8)              (12 MOD 4)
            Block                       1111111111222222 2 22233
       ornotthisentrycontainsavalidaddress.Ifthebitisnotset,therecannotbea
                                              Block 01234567
                no. 012345678901234                         Block 01234567
                                                   56789012345678901                 Block 01234567
       matchonthisaddress.                    no.                         no.                        no.
           Beforeproceedingtothenextquestion,let’sexploretherelationshipofapro-
       cessoraddresstothecache.FigureB.3showshowanaddressisdivided.Theﬁrst
         Memory                           Cache
       divisionisbetweentheblockaddressandtheblockoffset.Theblockframe
       addresscanbefurtherdividedintothetagﬁeldandtheindexﬁeld.Theblock

                                                                                                              Set Set Set Set
         FigureB.2Thisexamplecachehaseightblockframesandmemoryhas32blocks.                                    0 1 2 3
                                        Block address                            Block
         Thethreeoptionsforcaches   areshown   lefttoright. Infullyassociative, block 12 from
                                   Tag                      Block  frame address
                                                                Index            offset                                                        © Elsevier 2025
         thelowerlevelcangointoanyoftheeightblockframesofthecache.Withdirect
                                                   Block                              1111111111222222 2 22233
         mapped,block12canonlybeplacedinto      block
                                                      no.    ©frame
                                                                 20264(12   modulo
                                                                          Brett         8).Setassociative,
                                                                                  H. Meyer
                                                             012345678901234
       FigureB.3Thethreeportionsofanaddressinasetassociativeordirect-mapped                                     ECSE 425, W-26, Lecture 4
                                                                                                   56789012345678901                        18
         which has some ofboth features,allows  the block  tobe placed anywhere
       cache.Thetagisusedtocheckalltheblocksintheset,andtheindexisusedto     inset0(12
         modulo
       select    4).With
              theset.    twoblocks
                       Theblockoffsetperset,
                                        isthe  thismeans
                                               address        block
                                                         ofthe       12can
                                                                  desired databeplaced
                                                                                 within    either
                                                                                         the       in
                                                                                              block.  block
                                                                                                      Fully
```

![page 190 image](images/img-190-469.png)

![page 190 image](images/img-190-470.png)

## PDF Page 191

```
          associative.Asetisagroupofblocksinthecache.Ablockisﬁrstmapped
          ontoaset,andthentheblockcanbeplacedanywherewithinthatset.The
         Theanswerstothesequestionshelpusunderstandthedifferenttrade-offsof
          setisusuallychosenbybitselection;thatis,

Q1: Fully Associative Cache
         memoriesatdifferentlevelsofahierarchy;hence,weaskthesefourquestions                                                                                B.1 Introd
         oneveryexample.
                   (Blockaddress)MOD(Numberofsetsincache)

          Q1:Where CanaBlockbePlacedinaCache?
           Iftherearenblocksinaset,thecacheplacementiscalledn-wayset                             Q1:Wherecanablockbeplacedintheupperlevel?(block
           associative.                                                                                         Q2:Howisablockfoundifitisintheupperlevel?(block
         FigureB.2showsthattherestrictionsonwhereablockisplacedcreatethreecat-

• Fully associative, or m-way set associative
         egories
       The rangeofcacheorganization:
                   ofcachesfromdirectmappedtofullyassociativeisreallyacontinuum
       oflevelsofsetassociativity.Directmappedissimplyone-waysetassociative,
       andafullyassociativecachewithm   blockscouldbecalled“m-wayset  associa-
                                                                                                                Q3:Whichblockshouldbereplacedonamiss?(blockrepl
                                                                                                                Q4:Whathappensonawrite?(writestrategy)
                     Fully associative:         Direct mapped:           Set associative:

  – A block can appear anywhere in the cache (set)
       tive.”Equivalently,directmappedcanbethoughtofashavingmsets,andfully
                     block 12 can go            block 12 can go          block 12 can go
                                                                                                             Theanswerstothesequestionshelpusunderstandthediffer
                     anywhere
       associativeashavingoneset.            only into block 4        anywhere in set 0
                                                 (12 MOD 8)                (12 MOD 4)                        memoriesatdifferentlevelsofahierarchy;hence,weaskthe
           Thevastmajorityofprocessorcachestodayaredirectmapped,two-wayset                       oneveryexample.
       associative,orfour-waysetassociative,forreasonswewillseeshortly.
             Block 01234567       Block 01234567      Block 01234567
                no.                            no.                             no.
                                                                                                             Q1:WhereCanaBlockbePlacedinaCache?
        Q2:HowIsaBlockFoundIfItIsintheCache?
          Cache                                                                                              FigureB.2showsthattherestrictionsonwhereablockisplaced
        Cacheshaveanaddresstagoneachblockframethatgivestheblockaddress.The                    egoriesofcacheorganization:
        tagofeverycacheblockthatmightcontainthedesiredinformationischeckedto
        seeifitmatchestheblockaddressfromtheprocessor.Asarule,allpossibletags
                                                                                                                       Fully associative:             Direct mapped:
        aresearchedinparallelbecausespeediscritical.                  Set Set Set Set
                                                                                                                       block 12 can go                block 12 can go
                                                                               0 1 2 3
            Theremustbeawaytoknowthatacacheblockdoesnothavevalidinfor-                                  anywhere                        only into block 4
                     Block frame address
        mation.The  mostcommonprocedureistoaddavalidbittothetagtosaywhether                                                           (12 MOD 8)
             Block                       1111111111222222 2 22233
        ornotthisentrycontainsavalidaddress.Ifthebitisnotset,therecannotbea
                 no. 012345678901234 56789012345678901                            Block 01234567        Block     01234567      Block
        matchonthisaddress.                                                                                     no.                          no.                            no.
            Beforeproceedingtothenextquestion,let’sexploretherelationshipofapro-
        cessoraddresstothecache.FigureB.3showshowanaddressisdivided.Theﬁrst
          Memory                                                                                             Cache
        divisionisbetweentheblockaddressandtheblockoffset.Theblockframe
        addresscanbefurtherdividedintothetagﬁeldandtheindexﬁeld.Theblock

          FigureB.2Thisexamplecachehaseightblockframesandmemoryhas32blocks.
                                         Block address                        Block
          Thethreeoptionsforcaches
                                    Tag areshownlefttoright.
                                                              IndexInfullyassociative, block12from
                                                                              offset                                  Block frame address             © Elsevier 2025
          thelowerlevelcangointoanyoftheeightblockframesofthecache.Withdirect                  Block                      1111111111222222 2
          mapped,block12canonlybeplacedintoblock   ©frame
                                                               20264(12  modulo
                                                                       Brett         8).Setassociative,
                                                                               H. Meyer
        FigureB.3Thethreeportionsofanaddressinasetassociativeordirect-mapped                                ECSE 425, W-26, Lecture
                                                                                                                   no. 012345678901234    4       19
                                                                                                                                                     567890123456
          which has some ofboth features,allows theblocktobe placed anywhere
        cache.Thetagisusedtocheckalltheblocksintheset,andtheindexisusedto inset0(12
          modulo
        select    4).With
               theset.    twoblocks
                        Theblockoffsetperset,
                                         isthe  thismeans
                                                address      block
                                                         ofthe    12can
                                                                desireddatabeplaced
                                                                              within    either
                                                                                      the       in
                                                                                           block.  block
                                                                                                   Fully
```

![page 191 image](images/img-191-471.png)

![page 191 image](images/img-191-472.png)

## PDF Page 192

```
        associative,orfour-waysetassociative,forreasonswewillseeshortly.

Q1: Caches
    Generalized                 Associativity
        Q2:HowIsaBlockFoundIfItIsintheCache?
          haveanaddresstagoneachblockframethatgivestheblockaddress.The
• m blocks      incache
    tagofevery    cache,      nmight
                        blockthat blocks
                                        containin  a set,
                                                thedesired   s setsisin
                                                            information    cache
                                                                         checkedto
       seeifitmatchestheblockaddressfromtheprocessor.Asarule,allpossibletags
    – m=s*n
       aresearchedinparallelbecausespeediscritical.
           Theremustbeawaytoknowthatacacheblockdoesnothavevalidinfor-
• n-way set associative => n > 1 and s > 1
       mation.Themostcommonprocedureistoaddavalidbittothetagtosaywhether
       ornotthisentrycontainsavalidaddress.Ifthebitisnotset,therecannotbea
    – fully    associative => n = m and s = 1 (m-way s.a.)
       matchonthisaddress.
    – direct
           Beforemapped       =>the
                   proceedingto   nnext
                                      = 1question,
                                             and slet’s
                                                      =m     (1-way
                                                         explore         s.a.) ofapro-
                                                                  therelationship
       cessoraddresstothecache.FigureB.3showshowanaddressisdivided.Theﬁrst
• Mapping: set number is called index
       divisionisbetweentheblockaddressandtheblockoffset.Theblockframe
       addresscanbefurtherdividedintothetagﬁeldandtheindexﬁeld.Theblock
• index = block address mod s
                                         Block address                    Block
                                   Tag                     Index          offset
                                                                                             © Elsevier 2025
        FigureB.3Thethreeportionsofanaddressinasetassociativeordirect-mapped

        cache.Thetagisusedtocheckalltheblocksintheset,andtheindexisusedto
```

![page 192 image](images/img-192-473.png)

![page 192 image](images/img-192-474.png)

## PDF Page 193

```
Q1: Trade-offs
• Fully associative vs. Direct mapped:
   – Former: Slow and complex, but the best hit rate
   – Latter: Fast and simple, but more misses
• Set associative caches balance between the two
   – Even low-level caches are increasingly set-associative
   – E.g., Zen 5: 12-way set-associative L1D$
• Full associativity is reserved for special use cases
   – E.g., L1 TLBs with 10s of entries
```

![page 193 image](images/img-193-475.png)

![page 193 image](images/img-193-476.png)

## PDF Page 194

```
        associative,orfour-waysetassociative,forreasonswewillseeshortly.

Q2: Caches
    Block       Identification
        Q2:HowIsaBlockFoundIfItIsintheCache?
          haveanaddresstagoneachblockframethatgivestheblockaddress.The
• Caches      hold
     tagofevery    ablock
                  cache subset      ofcontain
                             thatmight blocks      in main
                                               thedesired         memory
                                                           informationischeckedto
       seeifitmatchestheblockaddressfromtheprocessor.Asarule,allpossibletags
    – Many       blocks map to one or a few entries in cache
       aresearchedinparallelbecausespeediscritical.
    – How       is a block found if it is in the cache?
           Theremustbeawaytoknowthatacacheblockdoesnothavevalidinfor-
       mation.Themostcommonprocedureistoaddavalidbittothetagtosaywhether
• Divide the memory address into fields
       ornotthisentrycontainsavalidaddress.Ifthebitisnotset,therecannotbea
• Block address (higher-order bits)
       matchonthisaddress.
           Beforeproceedingtothenextquestion,let’sexploretherelationshipofapro-
    – Indicates
       cessoraddressthe    block
                       tothe       number
                             cache.Figure        in how
                                           B.3shows  memory
                                                           anaddresswe     will access
                                                                                   Theﬁrst
                                                                        isdivided.
       divisionisbetweentheblockaddressandtheblockoffset.Theblockframe
• Block offset (lower-order bits)
       addresscanbefurtherdividedintothetagﬁeldandtheindexﬁeld.Theblock
    – Indicates the data within a block we want to retrieve
                                         Block address                    Block
                                   Tag                     Index          offset
                                                                                             © Elsevier 2025
        FigureB.3Thethreeportionsofanaddressinasetassociativeordirect-mapped

        cache.Thetagisusedtocheckalltheblocksintheset,andtheindexisusedto
```

![page 194 image](images/img-194-477.png)

![page 194 image](images/img-194-478.png)

## PDF Page 195

```
                     divisionisbetweentheblockaddressandtheblockoffset.Theblockframe
                     addresscanbefurtherdividedintothetagﬁeldandtheindexﬁeld.Theblock
       Q2: Address Fields
                                                      Block address                     Block                  © Elsevier 2025
                                                Tag                         Index       offset

       • Block    offset: identifies a byte
            FigureB.3Thethreeportionsofanaddressinasetassociativeordirect-mapped
            cache.Thetagisusedtocheckalltheblocksintheset,andtheindexisusedto
                     selecttheset.Theblockoffsetistheaddressofthedesireddatawithintheblock.Fully
               – How many bits are needed if a cache block is 64B?
                     associativecacheshavenoindexﬁeld.

       • Index: identifies a set
               – A cache with 2n sets requires an n-bit index
eyer (brett.meyer@mcgill.ca)                                                                                       Copyright Elsevier 20

               – How many bits are needed if a 64KB direct-mapped
                 cache has 64B blocks?
```

![page 195 image](images/img-195-479.png)

![page 195 image](images/img-195-480.png)

## PDF Page 196

```
                     divisionisbetweentheblockaddressandtheblockoffset.Theblockframe
                     addresscanbefurtherdividedintothetagﬁeldandtheindexﬁeld.Theblock
       Q2: Address Fields
                                                  Block address                 Block                 © Elsevier 2025
                                            Tag                         Index   offset

       • Tag:FigureB.3Thethreeportionsofanaddressinasetassociativeordirect-mapped
                disambiguates between the (many) memory
            cache.Thetagisusedtocheckalltheblocksintheset,andtheindexisusedto
         blocks      that map to the same set
            selecttheset.Theblockoffsetistheaddressofthedesireddatawithintheblock.Fully
            associativecacheshavenoindexﬁeld.

               – Compared to determine if a hit has occurred
               – How many tag bits are stored with a cache block for a
eyer (brett.meyer@mcgill.ca)                                                                              Copyright Elsevier 20

                 64KB direct-mapped cache with 64B blocks assuming
                 a 32-bit computer?
```

![page 196 image](images/img-196-481.png)

![page 196 image](images/img-196-482.png)

## PDF Page 197

```
Q1 and Q2: Questions
1. Which cache type has the largest tag field?
2. Why do direct-mapped caches experience the
   worst hit rate?
3. Why do fully-associative caches experience the
   worst hit time?
```

![page 197 image](images/img-197-483.png)

![page 197 image](images/img-197-484.png)

## PDF Page 198

```
Q2: Block Identification by Type
• Searching for a matching block
  – Use index to find the correct set
  – Check valid bit to confirm the presence of data
  – Use tag to determine if correct data is present
• Direct mapped—1 comparison
  – Index directly provides set in cache
```

![page 198 image](images/img-198-485.png)

![page 198 image](images/img-198-486.png)

## PDF Page 199

```
Q2: Block Identification by Type
• n-way set associative (n > 1)—n comparisons
  – Index identifies the set, n tags to compare
  – As n increases, index shrinks and tag grows
• Fully associative
  – No index, only tag; compare all tags in the cache
• Parallel tag comparison minimizes hit time
```

![page 199 image](images/img-199-487.png)

![page 199 image](images/img-199-488.png)

## PDF Page 200

```
                                                      togrowthevirtualaddressinfuturemicroprocessors.
                                                           Thephysicaladdresscomingintothecacheisdividedintotwoﬁelds:the
                                                                                                      6
                                                      blockaddressandthe6-bitblockoffset(64¼2 and34þ6¼40).Theblockad

Example: Opteron’s 2-way S.A. Cache                   isfurtherdividedintoanaddresstagandcacheindex.Step1showsthisdivi
                                                           Thecacheindexselectsthetagtobetestedtoseeifthedesiredblockis
                                                      cache.Thesizeoftheindexdependsoncachesize,blocksize,andsetas
                                                      tivity.FortheOpteroncachethesetassociativityissettotwo,andwecal

• Opteron: AMD x86
                                                      theindexasfollows:                              © Elsevier 2025

                                                              Block     1

  server-class CPU
                                              Block address offset                                                  CPU
                                             <25>       <9> <6>                                                    address
                                              Tag       Index                                                       Data Data
                                                                                                                    in   out

  – 2003-2017                                                   Valid
                                                                <1>
                                                                        Tag
                                                                        <25>
                                                                                       Data
                                                                                       <64>
                                                            2

• How much data
                                            (512
                                           blocks)

  storage?
                                                                  3
                                                                            =?

                                                            2
                                            (512

• How much total
                                           blocks)

                                                                  3                           2:1 mux
                                                                            =?

  storage?                                                                                       4
                                                                                                                       Victim
                                                                                                                       buffer

                                                                                                          Lower-level memory

                     © 2026  Brett H. Meyer
                        Figure                                             ECSE 425, W-26, Lecture
                               B.5TheorganizationofthedatacacheintheOpteronmicroprocessor.    4 KiB 28
                                                                                                     The64   cacheistwo-w
                         associativewith64-byteblocks.The9-bitindexselectsamong512sets.Thefourstepsofareadhit,shownasc
                         numbersinorderofoccurrence,labelthisorganization.Threebitsoftheblockoffsetjointheindextosupp
```

![page 200 image](images/img-200-489.png)

![page 200 image](images/img-200-490.png)

## PDF Page 201

```
Q3: Block Replacement
• When a cache miss occurs, what block should be
  replaced with the requested data?
• Direct mapped— no choice!
   – Index specifies the block for replacement
   – Advantage: fast, simple logic
   – Disadvantage: higher miss rates
• Fully- or set-associate
   – We can choose among each block in the indexed set
   – Good choices reduce miss rates
```

![page 201 image](images/img-201-491.png)

![page 201 image](images/img-201-492.png)

## PDF Page 202

```
Q3: Replacement Policies
• Random— simple!
• Least-recently used (LRU)
  – Recently accessed blocks will likely be accessed again
  – The converse is also true: blocks not recently
    accessed are less likely to be accessed again
• True LRU is too expensive: estimate it
  – E.g., record when blocks are accessed; periodically
    clear “accessed” bit
```

![page 202 image](images/img-202-493.png)

![page 202 image](images/img-202-494.png)

## PDF Page 203

```
Q3: Replacement Policies
• First in, first out (FIFO)
   – Replace oldest block
   – Another approximation of LRU
• Bélády’s Algorithm
   – Replace the block that is needed least soonest
   – This would be optimal; it’s also impractical*
• There are many others!
  We could, but probably shouldn’t, use ML for this (for caches)
```

![page 203 image](images/img-203-495.png)

![page 203 image](images/img-203-496.png)

## PDF Page 204

```
Q3: Replacement Policies
                                                                                                       © Elsevier 2025
B-10 ■ AppendixBReviewofMemoryHierarchy

FigureB.4Datacachemissesper1000instructionscomparingleastrecentlyused,random,andﬁrstin,ﬁrstout
Average data cache misses per 1000 instructions on the DEC Alpha architecture executing
replacementforseveralsizesandassociativities.ThereislittledifferencebetweenLRUandrandomforthelargest
10 SPEC2000
size            benchmarks
    cache,withLRU            (64B
                    outperforming theblocks).
                                       othersforsmallercaches.FIFOgenerallyoutperformsrandominthesmaller
cachesizes.Thesedatawerecollectedforablocksizeof64bytesfortheAlphaarchitectureusing10SPEC2000
benchmarks.FivearefromSPECint2000(gap,gcc,gzip,mcf,andperl)andﬁvearefromSPECfp2000(applu,art,
equake,lucas,andswim).Wewillusethiscomputerandthesebenchmarksinmostﬁguresinthisappendix.

                            correspondingtoasingleway(awayisbankinasetassociativecache;thereare
```

![page 204 image](images/img-204-497.png)

![page 204 image](images/img-204-498.png)

## PDF Page 205

```
Q4: Write Strategy
• RISC-V programs (SPECint2006) are on average
  – 11% stores (17-35%), and
  – 25% loads (6-23%)
• Writes are therefore 11 / (100 + 25 + 11) = 8%
  of all memory traffic
• Writes are likewise 11 / (25 + 11) = 30%
  of data cache traffic
• Making the common case fast means we … ???
```

![page 205 image](images/img-205-499.png)

![page 205 image](images/img-205-500.png)

## PDF Page 206

```
Q4: Write Strategy
• Two conflicting design principles
  – Make the common case fast by optimizing reads
  – Amdahl’s Law suggests we not neglect writes
```

![page 206 image](images/img-206-501.png)

![page 206 image](images/img-206-502.png)

## PDF Page 207

```
                                                         togrowthevirtualaddressinfuturemicroprocessors.
                                                              Thephysicaladdresscomingintothecacheisdividedintotwoﬁelds:the
                                                                                                         6
                                                         blockaddressandthe6-bitblockoffset(64¼2 and34þ6¼40).Theblockad

Q4: Reads vs. Writes                                     isfurtherdividedintoanaddresstagandcacheindex.Step1showsthisdivi
                                                              Thecacheindexselectsthetagtobetestedtoseeifthedesiredblockis
                                                         cache.Thesizeoftheindexdependsoncachesize,blocksize,andsetas
                                                         tivity.FortheOpteroncachethesetassociativityissettotwo,andwecal

• Making reads fast is easy
                                                         theindexasfollows:                              © Elsevier 2025

                                                                 Block     1
                                                                                                                       CPU

  – Read block(s) at the same
                                                 Block address offset
                                                <25>       <9> <6>                                                    address
                                                 Tag       Index                                                       Data Data

    time we compare tags
                                                                                                                       in   out

                                                                   Valid   Tag            Data

  – Data is ignored (wasting
                                                                   <1>     <25>           <64>
                                               (512            2
                                              blocks)

    energy*) on tag mismatch                                         3
                                                                               =?

• Why can’t we do this for                     (512
                                              blocks)
                                                               2

  writes?                                                            3
                                                                               =?
                                                                                                 2:1 mux

                                                                                                    4
                                                                                                                          Victim
                                                                                                                          buffer

                                                                                                             Lower-level memory

                        © 2026  Brett H. Meyer
                           Figure                                             ECSE 425, W-26, Lecture
                                  B.5TheorganizationofthedatacacheintheOpteronmicroprocessor.    4 KiB 35
                                                                                                        The64   cacheistwo-w
                            associativewith64-byteblocks.The9-bitindexselectsamong512sets.Thefourstepsofareadhit,shownasc
                            numbersinorderofoccurrence,labelthisorganization.Threebitsoftheblockoffsetjointheindextosupp
```

![page 207 image](images/img-207-503.png)

![page 207 image](images/img-207-504.png)

## PDF Page 208

```
                                                           togrowthevirtualaddressinfuturemicroprocessors.
                                                                Thephysicaladdresscomingintothecacheisdividedintotwoﬁelds:the
                                                                                                           6
                                                           blockaddressandthe6-bitblockoffset(64¼2 and34þ6¼40).Theblockad

Q4: Reads vs. Writes                                       isfurtherdividedintoanaddresstagandcacheindex.Step1showsthisdivi
                                                                Thecacheindexselectsthetagtobetestedtoseeifthedesiredblockis
                                                           cache.Thesizeoftheindexdependsoncachesize,blocksize,andsetas
                                                           tivity.FortheOpteroncachethesetassociativityissettotwo,andwecal

• Writes are naturally
                                                           theindexasfollows:                              © Elsevier 2025

  slower
                                                                   Block     1
                                                   Block address offset                                                  CPU
                                                  <25>       <9> <6>                                                    address
                                                   Tag       Index                                                       Data Data

  – We cannot update data
                                                                                                                         in   out

                                                                     Valid   Tag            Data

    until after tag                              (512            2
                                                                     <1>     <25>           <64>

    comparison
                                                blocks)

                                                                       3
                                                                                 =?

  – Writes can also be of                        (512
                                                                 2

    variable width                              blocks)

                                                                       3                           2:1 mux

     • Reads too, but again,                                                     =?
                                                                                                      4

       the only cost is energy*                                                                                             Victim
                                                                                                                            buffer

                                                                                                               Lower-level memory

                          © 2026  Brett H. Meyer
                             Figure                                             ECSE 425, W-26, Lecture
                                    B.5TheorganizationofthedatacacheintheOpteronmicroprocessor.    4 KiB 36
                                                                                                          The64   cacheistwo-w
                              associativewith64-byteblocks.The9-bitindexselectsamong512sets.Thefourstepsofareadhit,shownasc
                              numbersinorderofoccurrence,labelthisorganization.Threebitsoftheblockoffsetjointheindextosupp
```

![page 208 image](images/img-208-505.png)

![page 208 image](images/img-208-506.png)

## PDF Page 209

```
Q4: Two Write Policies
• Write-through                                                                                          2.1 Introduction ■ 95

  – Write to block if present in cache        L1
                                              C
                                                          L2
                                                          C      Memory

  – Write to block in next lower-level simultaneously
                               CPU            a           a       bus
                                                                            Memory                     Storage
                             Registers         c           c
                                              h           h
                                              e           e
                                                                                                         Flash
                                                                                                        memory

• E.g., write to L1 and L2 at the same time
                              Register      Level 1     Level 2              Memory
                                                                                                       reference
                             reference       Cache      Cache             reference
                                           reference   reference
                     Size: 1000 bytes       0 KB       256 KB                 4-8GB                    32-128GB
                     Speed: 300 ps          1 ns       5-10 ns              50–100 ns                  25–50 us

  – Or, e.g., to L2 and main memory at the same time
            (A)                            Memory hierarchy for a personal mobile device
                                                                                                         2.1 Introduction ■ 95
                                               L1          L2          L3
                                               C           C           C     Memory
                               CPU              a           a          a      bus
                                               L1          L2                              Memory                    Storage
                             Registers          c           c           c
                                               Ch          Ch   Memory h
                               CPU             ae          ae    bus e
                                                                            Memory                     Storage        Flash
                            Registers           c           c
                                               h           h                                                         memory
                             Register       Level 1     Level 2     Level 3                 Memory
                                               e           e                                                        reference
                            reference        Cache      Cache      Cache                reference     Flash
                                           reference   reference   reference                            memory
                             Register       Level 1     Level 2             Memory
                                                                                                       reference
            Laptop   Size:  reference
                              2000 bytes     Cache
                                            32-64 KB     Cache
                                                        0.5-1 MB    4-8 MBreference       16-64 GB                   0.5-2 TB
                     Speed:     200 ps     reference
                                             1 ns      reference
                                                          3–8 ns   10-15 ns               50–100 ns                50-100 uS
            Desktop Size: 1000 bytes
                            4000 bytes      0  KB KB 256
                                           64-128        KBMB
                                                      0.5-1         16-64 MB 4-8GB        16-128 GB 32-128GB         0.5-4 TB
                    Speed: 300  psps
                              200           11 ns
                                               ns    5-10
                                                      3–10nsns      10–20 ns50–100 ns   50–100 ns 25–50 us     50-100 uS

            (B)
            (A)                                    Memory hierarchy
                                           Memory hierarchy           for a mobile
                                                            for a personal  laptop or a desktop
                                                                                   device                                                         © Elsevier 2025

                                            L1L1
                                                   © L2
                                                     2026 Brett
                                                            L3
                                                                H. Meyer                                                         ECSE 425, W-26, Lecture 4    37
                                                          L2           L3
                                            CC          CC           C C Memory                                       Disk storage
                                                                          Memory
                             CPU            aa          aa           a a  bus                           I/O bus
                              CPU                                           bus           Memory
                                             c          c            c                     Memory                    Storage
```

![page 209 image](images/img-209-507.png)

![page 209 image](images/img-209-508.png)

## PDF Page 210

```
Q4: Write-through
• Advantages
  – Simple, easy to implement
  – Cache is always clean
     • Read misses never result in writes (of dirty data) to lower
       levels of the hierarchy
     • Reduces the complexity of cache coherence
       (caching of shared data in multiprocessors)
```

![page 210 image](images/img-210-509.png)

![page 210 image](images/img-210-510.png)

## PDF Page 211

```
Q4: Write-through
• Disadvantages
  – Results in high traffic to the next level of memory
  – This is primarily a power/energy concern
```

![page 211 image](images/img-211-511.png)

![page 211 image](images/img-211-512.png)

## PDF Page 212

```
Q4: Write-through
• We can use a write buffer to avoid stalling on writes
   – À la ARM Cortex A7 in-order CPU
   – Executing other instructions while memory is updated
   – This makes write non-blocking
• Loads must check the write buffer for up-to-date
  data
   – If data is cached, but the write is buffered, the memory
     system doesn’t contain the correct value
```

![page 212 image](images/img-212-513.png)

![page 212 image](images/img-212-514.png)

## PDF Page 213

```
Q4: Two Write Policies
• Write-back                                                                                             2.1 Introduction ■ 95

  – Only write to cache        CPU
                                              L1
                                              C
                                              a
                                                          L2
                                                          C
                                                          a
                                                                 Memory
                                                                  bus
                                                                            Memory                     Storage
                                               c           c

  – Updated (dirty) blocks are only written to memory on
                             Registers
                                              h           h
                                              e           e
                                                                                                         Flash
                                                                                                        memory
                              Register      Level 1     Level 2              Memory
                                                                                                       reference

    replacement
                             reference       Cache      Cache             reference
                                           reference   reference
                     Size: 1000 bytes       0 KB       256 KB                 4-8GB                    32-128GB
                     Speed: 300 ps          1 ns       5-10 ns              50–100 ns                  25–50 us

            (A)                            Memory hierarchy for a personal mobile device
                                                                                                         2.1 Introduction ■ 95
                                               L1          L2          L3
                                               C           C           C     Memory
                               CPU              a           a          a      bus
                                               L1          L2                              Memory                    Storage
                             Registers          c           c           c
                                               Ch          Ch   Memory h
                               CPU             ae          ae    bus e
                                                                            Memory                     Storage        Flash
                            Registers           c           c
                                               h           h                                                         memory
                             Register       Level 1     Level 2     Level 3                 Memory
                                               e           e                                                        reference
                            reference        Cache      Cache      Cache                reference     Flash
                                           reference   reference   reference                            memory
                             Register       Level 1     Level 2             Memory
                                                                                                       reference
            Laptop   Size:  reference
                              2000 bytes     Cache
                                            32-64 KB     Cache
                                                        0.5-1 MB    4-8 MBreference       16-64 GB                   0.5-2 TB
                     Speed:     200 ps     reference
                                             1 ns      reference
                                                          3–8 ns   10-15 ns               50–100 ns                50-100 uS
            Desktop Size: 1000 bytes
                            4000 bytes      0  KB KB 256
                                           64-128        KBMB
                                                      0.5-1         16-64 MB 4-8GB        16-128 GB 32-128GB         0.5-4 TB
                    Speed: 300  psps
                              200           11 ns
                                               ns    5-10
                                                      3–10nsns      10–20 ns50–100 ns   50–100 ns 25–50 us     50-100 uS

           (B)
           (A)                                     Memory hierarchy
                                           Memory hierarchy           for a mobile
                                                            for a personal  laptop or a desktop
                                                                                   device                                                         © Elsevier 2025

                                            L1L1
                                                   © L2
                                                     2026 Brett
                                                            L3
                                                                H. Meyer                                                         ECSE 425, W-26, Lecture 4    41
                                                          L2           L3
                                            CC          CC           C C Memory                                       Disk storage
                                                                          Memory
                             CPU            aa          aa           a a  bus                           I/O bus
                              CPU                                           bus           Memory
                                             c          c            c                     Memory                    Storage
```

![page 213 image](images/img-213-515.png)

![page 213 image](images/img-213-516.png)

## PDF Page 214

```
Q4: Write-back
• Advantages
  – Most writes occur at the speed of the cache
     • (Not a big win when write-through is non-blocking)
  – Multiple writes to cache are aggregated in one write
    to the next level
     • Reduces memory bandwidth (useful in multiprocessors)
     • Reduces power/energy use (useful all the time)
```

![page 214 image](images/img-214-517.png)

![page 214 image](images/img-214-518.png)

## PDF Page 215

```
Q4: Write-back
• We must maintain a dirty bit for each block
  – Dirty is set on block modification
• Clean (!dirty) blocks are overwritten on replacement
• Dirty blocks are written to next level on replacement
  – Dirty is reset on replacement
• Cache management (finite-state machine) is more
  complex; worst-case delay is worse, too
```

![page 215 image](images/img-215-519.png)

![page 215 image](images/img-215-520.png)

## PDF Page 216

```
Q4: Policies are set per cache
• L1 is often write-back                                                                                 2.1 Introduction ■ 95

  – Reduces traffic to L2 and beyond, saving power
                               CPU
                                              L1
                                              C
                                              a
                                                          L2
                                                          C
                                                          a
                                                                 Memory
                                                                  bus
                                                                            Memory                     Storage
                             Registers         c           c

• L2 is often write-through
                                              h           h
                                              e           e
                                                                                                         Flash
                                                                                                        memory
                              Register      Level 1     Level 2              Memory
                                                                                                       reference
                             reference       Cache      Cache             reference
                                           reference   reference

  – Advantages for shared memory multiprocessor
            (A)
                     Size: 1000 bytes
                     Speed: 300 ps
                                            0 KB
                                            1 ns
                                                       256 KB
                                                       5-10 ns
                                                                              4-8GB
                                                                            50–100 ns

                                           Memory hierarchy for a personal mobile device
                                                                                                       32-128GB
                                                                                                       25–50 us

    workloads                                  L1          L2          L3
                                                                                                         2.1 Introduction ■ 95

                                               C           C           C     Memory
                               CPU              a           a          a      bus
                                               L1          L2                              Memory                    Storage
                             Registers          c           c           c
                                               Ch          Ch   Memory h
                               CPU             ae          ae    bus e
                                                                            Memory                     Storage        Flash
                            Registers           c           c
                                               h           h                                                         memory
                             Register       Level 1     Level 2     Level 3                 Memory
                                               e           e                                                        reference
                            reference        Cache      Cache      Cache                reference     Flash
                                           reference   reference   reference                            memory
                             Register       Level 1     Level 2             Memory
                                                                                                       reference
            Laptop   Size:  reference
                              2000 bytes     Cache
                                            32-64 KB     Cache
                                                        0.5-1 MB    4-8 MBreference       16-64 GB                   0.5-2 TB
                     Speed:     200 ps     reference
                                             1 ns      reference
                                                          3–8 ns   10-15 ns               50–100 ns                50-100 uS
            Desktop Size: 1000 bytes
                            4000 bytes      0  KB KB 256
                                           64-128        KBMB
                                                      0.5-1         16-64 MB 4-8GB        16-128 GB 32-128GB         0.5-4 TB
                    Speed: 300  psps
                              200           11 ns
                                               ns    5-10
                                                      3–10nsns      10–20 ns50–100 ns   50–100 ns 25–50 us     50-100 uS

            (B)
            (A)                                    Memory hierarchy
                                           Memory hierarchy           for a mobile
                                                            for a personal  laptop or a desktop
                                                                                   device                                                         © Elsevier 2025

                                            L1L1
                                                   © L2
                                                     2026 Brett
                                                            L3
                                                                H. Meyer                                                         ECSE 425, W-26, Lecture 4    44
                                                          L2           L3
                                            CC          CC           C C Memory                                       Disk storage
                                                                          Memory
                             CPU            aa          aa           a a  bus                           I/O bus
                              CPU                                           bus           Memory
                                             c          c            c                     Memory                    Storage
```

![page 216 image](images/img-216-521.png)

![page 216 image](images/img-216-522.png)

## PDF Page 217

```
Q4: Two Write Miss Policies
• Write-allocate
  – Write misses act like read misses
  – Retrieve the block, then proceed as if access was a hit
  – Standard for write-back caches (locality)
• No-write-allocate
  – Modify the block directly in lower-level memory
  – Standard for write-through caches
```

![page 217 image](images/img-217-523.png)

![page 217 image](images/img-217-524.png)

## PDF Page 218

```
Q4: Worst-case Cache Behavior
Write-back, write-allocate, write request:
1. Check tag, miss
2. Check dirty bit, dirty, write-back to next level
  – The cache must wait since there is another request
3. Forward request to next level, wait for data
4. Update data upon arrival
```

![page 218 image](images/img-218-525.png)

![page 218 image](images/img-218-526.png)

## PDF Page 219

```
Average Memory Access Time
• There are two key performance metrics for caches
   – Miss rate
   – Average memory access time (AMAT)
• Miss rate is convenient
   – Accesses that miss / total accesses
   – Independent of cache latency
   – Independent of the behavior of the memory hierarchy
• AMAT is more useful, but requires more information

        !"!# = %&' '&)* + "&,, -.'* ⋅ "&,, 0*1.2'3
        Lower miss rate does not guarantee lower AMAT!
```

![page 219 image](images/img-219-527.png)

![page 219 image](images/img-219-528.png)

## PDF Page 220

```
Example: Unified vs. Split L1 Caches
• Instruction and data streams are different
  – Instructions are fixed size and read-only
  – Instruction stream is very predictable
• Divide cache capacity between two caches
  – An instruction cache (I$) accessed during IF
  – A data cache (D$) accessed during MEM
```

![page 220 image](images/img-220-529.png)

![page 220 image](images/img-220-530.png)

## PDF Page 221

```
Example: Unified vs. Split L1 Caches
• 64 KB I$ and 64 KB D$ vs. 128 KB U$ (64B blocks each)
   – 64 KB I$ has 0.61 misses per 1000 instructions
   – 64 KB D$ has 36.9 misses per 1000 instructions
   – 128 KB U$ has 36.2 misses per 1000 instructions
• Assume
   – 10% of instructions are stores, 26% are loads
   – 1 cycle hit time, 150 cycle miss penalty
   – 1 extra cycle penalty for U$—structural hazard
• What is the AMAT in each case?
• Does miss rate predict AMAT?
```

![page 221 image](images/img-221-531.png)

![page 221 image](images/img-221-532.png)

## PDF Page 222

```
CPU Performance with Caches, Revisited
• Recall the processor performance equation:
      !"# %&'( = *! ⋅ !"* ⋅ !%
                                 -('./0 12344 5054(1
                = *! ⋅ !"*!"#$ +                     ⋅ !%
                                    *612/752&.6

                  CPI with perfect caching;          Average delay due to
                  includes hit time (1 CC)           imperfect caching

                 -('./0 355(11(1
= *! ⋅ !"*!"#$ +                 ⋅ -&11 /32( ⋅ -&11 8(63420 ⋅ !%
                   *612/752&.6
```

![page 222 image](images/img-222-533.png)

![page 222 image](images/img-222-534.png)

## PDF Page 223

```
Example: CPU Performance
• With a perfect cache                  • Direct mapped
   – CPI = 1.6                                 – Miss rate = 2.1%
   – CC = 0.35 ns                       • 2-way set associative
   – 1.4 mem refs / instruction                – CC2-way = 1.35 CC1-way
• Compare two 128 KB                           – Miss rate = 1.9%
  caches                                • What is CPU time in each
   – 64 bytes blocks                      case?
   – Miss penalty = 65 ns               • Does AMAT predict CPU
   – Hit time = 1 cc                      time?
```

![page 223 image](images/img-223-535.png)

![page 223 image](images/img-223-536.png)

## PDF Page 224

```
Caching’s Effect on Performance
• As CPI decreases (improves),
  – the relative penalty of a cache miss increases!
• With faster clocks, a fixed memory delay yields
  more stall cycles
```

![page 224 image](images/img-224-537.png)

![page 224 image](images/img-224-538.png)

## PDF Page 225

```
Caching’s Effect on Performance
• Amdahl’s Law states that:
  – if we decrease CPI,
  – but average memory access delay is fixed,
  – speedup is limited by the fraction of time spent
    computing relative to total execution time
          Execution timeold

                          1–F                           F
          Execution timenew

                          1–F                     F/S
```

![page 225 image](images/img-225-539.png)

![page 225 image](images/img-225-540.png)

## PDF Page 226

```
Out-of-Order Execution
• The miss penalty is different in this case
     – The CPU need not stall on a cache miss
     – Other, independent, instructions may proceed!
• What is the miss penalty for OOO CPUs?
     – Full latency of memory access? No
     – Just the part of it that couldn’t be hidden by working
       other instructions*
!"#$%& ()*++ ,&,+"(     !3(("(
                    =             ⋅ 9$)*+ #3(( +*)"1,& − ;<"%+*44"6 #3(( +*)"1,&
   .1()%2,)3$1        .1()%2,)3$1
```

![page 226 image](images/img-226-541.png)

![page 226 image](images/img-226-542.png)

## PDF Page 227

```
Next Time
• Cache Optimizations!
```

![page 227 image](images/img-227-543.png)

![page 227 image](images/img-227-544.png)


# Lecture 5
_PDF pages 228–254._

## PDF Page 228

```
 ECSE 425 Lecture 5
Cache Optimizations
  H&P Appendix B.3

     © Brett H. Meyer
```

![page 228 image](images/img-228-545.png)

## PDF Page 229

```
This Time
• Miss rate reduction
• Miss penalty reduction
• Hit time reduction
```

![page 229 image](images/img-229-547.png)

![page 229 image](images/img-229-548.png)

## PDF Page 230

```
Cache Optimizations
• AMAT = HitTime + MissRate × MissPenalty
• Improve performance by reducing each of the
  components
```

![page 230 image](images/img-230-549.png)

![page 230 image](images/img-230-550.png)

## PDF Page 231

```
Miss rate reduction
• Larger block size
• Larger cache size
• Higher associativity
```

![page 231 image](images/img-231-551.png)

![page 231 image](images/img-231-552.png)

## PDF Page 232

```
The Three Cs (of Cache Misses)
• Compulsory: first access to a block
  – First access always misses, regardless of organization
• Capacity: cache cannot contain all needed blocks
  – A block is retrieved, replaced, and retrieved again
  – Misses that would occur in a fully-associate cache
• Conflict: set cannot contain all needed blocks
  – Some FA cache hits are misses in an n-way SA cache if
    more than n requested blocks map to the same set
```

![page 232 image](images/img-232-553.png)

![page 232 image](images/img-232-554.png)

## PDF Page 233

```
                                            © Elsevier 2025
```

![page 233 image](images/img-233-555.png)

![page 233 image](images/img-233-556.png)

## PDF Page 234

```
Miss rate reduction #1: Larger blocks
• Larger blocks exploitB.3spatial     locality
                            SixBasicCacheOptimizations                                ■     B-27
    – Possibly at the expense of miss penalty
                       10%
                                    compulsory misses                                       4K

                                                              conflict, capacity misses

           Miss rate
                       5%

                                                                                            16K

                                                                                            64K
                                                                                            256K
                       0%
                             16     32             64              128                256          © Elsevier 2025
                                                 Block size

         FigureB.10Missrateversusblocksizeforﬁvedifferent-sizedcaches.Notethat
         missrateactuallygoesupiftheblocksizeistoolargerelativetothecachesize.Each
```

![page 234 image](images/img-234-557.png)

![page 234 image](images/img-234-558.png)

## PDF Page 235

```
Block Size Example
• Compare two caches with different block sizes
• Main memory
  – 80 cycle overhead
  – 16 B every 2 cycles (i.e., 16 B takes 82, 32 B takes 84)
• 4 KB, 16 B blocks
  – 8.57% miss rate
• 256 KB, 256 B blocks
  – 0.49% miss rate
• What is the AMAT for each?
```

![page 235 image](images/img-235-559.png)

![page 235 image](images/img-235-560.png)

## PDF Page 236

```
Block Size Caveat
• In 22 nm technology
  – 4 KB, 16 B blocks: access time = 0.10 ns
  – 256 KB, 256 B blocks: access time = 0.53 ns
• What does make the common case fast suggest?
• Want to play with caches?
  – CACTI 7.0!
  – 1.0 by Steve Wilton (UBC), Norm Jouppi (Google)
```

![page 236 image](images/img-236-561.png)

![page 236 image](images/img-236-562.png)

## PDF Page 237

```
Miss rate reduction #2: Larger Caches
• Higher cost, higher power, longer hit time
• But miss rate doesn’t fall linearly with size
  – If a cache can be enlarged to contain the working set, B-27           B.3 SixBasicCacheOptimizations ■

    performance jumps significantly!
                                                     10%

  – Capacity ↑4x capacity,                                                                                              4K

    Miss rate ↓50%
                                         Miss rate
                                                     5%

                                                                                                                        16K

                                                                                                                        64K
                                                                                                                        256K
                                                     0%
                                                           16     32              64             128             256
                                                                                Block size

                                     FigureB.10Missrateversusblocksizeforﬁvedifferent-sizedcaches.Notethat
                                       missrateactuallygoesupiftheblocksizeistoolargerelativetothecachesize.Each
                                       linerepresentsacacheofdifferentsize.FigureB.11showsthedatausedtoplotthese
```

![page 237 image](images/img-237-563.png)

![page 237 image](images/img-237-564.png)

## PDF Page 238

```
Miss rate reduction #3: Associativity
• 2-way set-associative cache of size N
   – Same miss rate as a direct-mapped cache of size 2N
   – This holds for cache sizes up to 128 KB
• 8-way set-associativity is practically equivalent to FA
   – As far as miss rates are concerned
   – This holds for caches up to 1024 KB
• As associativity increases, hit time increases
   – Due to increased search complexity
```

![page 238 image](images/img-238-565.png)

![page 238 image](images/img-238-566.png)

## PDF Page 239

```
Miss penalty reduction
• Multi-level caches
• Prioritize reads over writes
```

![page 239 image](images/img-239-567.png)

![page 239 image](images/img-239-568.png)

## PDF Page 240

```
Miss penalty reduction #1: Multi-level $
• Reduce miss penalty by adding a cache to the
  cache (to the cache …)!
• The penalty at a given level is determined by the
  AMAT of the next lower level

   !"!#! = %&' '&)*! + "&,, -.'*! ⋅ "&,, 0*1.2'3!
             "&,, 0*1.2'3! = !"!#!"#
```

![page 240 image](images/img-240-569.png)

![page 240 image](images/img-240-570.png)

## PDF Page 241

```
Multi-level Cache Performance
                                        L1          L2
                                        C           C      Memory
                         CPU            a           a       bus
                                                                      Memory                     Storage
                       Registers         c           c
                                        h           h
                                        e           e
                                                                                                   Flash

!"!#$# =                Register
                       reference
                                      Level 1
                                       Cache
                                     reference
                                                  Level 2
                                                   Cache
                                                 reference
                                                                       Memory
                                                                      reference
                                                                                                  memory
                                                                                                 reference

  %&' '&)*$# + "&,, -.'*$# ⋅
               Size: 1000 bytes
               Speed: 300 ps
                                      0 KB
                                      1 ns
                                                 256 KB
                                                 5-10 ns
                                                                        4-8GB
                                                                      50–100 ns
                                                                                                 32-128GB
                                                                                                 25–50 us

    (A) %&' '&)*
                $% + "&,, -.'*$% ⋅ "&,, 0*1.2'3$%
                                     Memory hierarchy for a personal mobile device
                                                                                                   2.1 Introduction ■ 95
                                         L1          L2          L3
                                         C           C           C     Memory
                         CPU              a           a          a        bus
                                         L1          L2                              Memory                       Storage
                       Registers          c           c           c
                                         Ch          Ch   Memory h
                         CPU             ae          ae    bus e
                                                                       Memory                    Storage           Flash
                      Registers           c           c
                                         h           h                                                            memory
                       Register       Level 1     Level 2     Level 3                Memory
                                         e           e                                                           reference
                      reference        Cache      Cache      Cache               reference      Flash
                                     reference   reference   reference                            memory
                       Register       Level 1     Level 2              Memory
                                                                                                 reference
      Laptop   Size:  reference
                        2000 bytes     Cache
                                      32-64 KB     Cache
                                                  0.5-1 MB    4-8 MB  reference     16-64 GB                      0.5-2 TB
               Speed:     200 ps     reference
                                       1 ns      reference
                                                    3–8 ns   10-15  ns              50–100 ns                   50-100 uS
     Desktop Size: 1000 bytes
                     4000 bytes       0  KB KB 256
                                     64-128        KBMB
                                                0.5-1         16-64 MB 4-8GB        16-128 GB 32-128GB            0.5-4 TB
             Speed: 300  psps
                       200            11 ns
                                         ns    5-10
                                                3–10nsns      10–20 ns50–100 ns   50–100 ns 25–50 us        50-100 uS

     (B)
     (A)                                     Memory hierarchy
                                     Memory hierarchy           for a mobile
                                                      for a personal  laptop or a desktop
                                                                             device                                               © Elsevier 2025

                                      L1L1        L2L2         L3L3
                                      CC          CC           C C Memory                                          Disk storage
                                                                    Memory
```

![page 241 image](images/img-241-571.png)

![page 241 image](images/img-241-572.png)

## PDF Page 242

```
Miss Rates in Multi-level Caches
• Miss rates are complicated in multi-level caches
• Local miss rate capture behavior in a single level
  – "&,, -.'*$# and "&,, -.'*$% are local miss rates
  – The local miss rate for L2 will be high!
• Global miss rate capture multi-level behavior
  – "&,, -.'*$# ⋅ "&,, -.'*$% is the global rate, the
    fraction of accesses that go to main memory
```

![page 242 image](images/img-242-573.png)

![page 242 image](images/img-242-574.png)

## PDF Page 243

```
Multi-level Cache Performance
• Misses per instruction may mitigate confusion
  around local/global miss rates
!4*-.5* )*)6-3 ,'.22, 0*- &1,'-78'&61 =
   "&,,*, 0*- &1,'-78'&61$# ⋅ %&' '&)*$% +
   "&,,*, 0*- &1,'-78'&61$% ⋅ "&,, 0*1.2'3$%
```

![page 243 image](images/img-243-575.png)

![page 243 image](images/img-243-576.png)

## PDF Page 244

```
         cachemissrateisnotagoodmeasureofsecondarycaches;itisafunctionofthe
         missrateoftheﬁrst-levelcache,andhencecanvarybychangingtheﬁrst-level
         cache.Thus,theglobalcachemissrateshouldbeusedwhenevaluatingsecond-

Miss Rates in Multi-level Caches
         levelcaches.
             Withthesedeﬁnitionsinplace,wecanconsidertheparametersofsecond-
         levelcaches.Theforemostdifferencebetweenthetwolevelsisthatthespeed
• 64 KB split L1$ with 2-way SA (LRU) L2$
         oftheﬁrst-levelcacheaffectstheclockrateoftheprocessor,whilethespeed
         ofthesecond-levelcacheonlyaffectsthemisspenaltyoftheﬁrst-levelcache.
  vs. single-level cache
                     100%
                            99% 99%           98%
                     90%                            96%                         Local miss rate
                                                       88%                      Global miss rate
                     80%
                                                                                Single cache miss rate
                     70%
                                                              67%
                     60%

         Miss rate
                     50%                                            55%
                                                                          51%
                     40%                                                        46%
                                                                                       39%
                     30%                                                                          34%
                     20%

                     10%    6%       5%       4%    4%   4%    3%   2%    2%    2%     1%         1%
                      0%        4%       4%           3%  3%
                            4        8        16    32 64 128 256 512       1024 2048 4096
                                                         Cache size (KB)                                 © Elsevier 2025
                                         © 2026 Brett H. Meyer
         FigureB.14Missratesversuscachesizeformultilevelcaches.                 ECSE 425, W-26, Lecture 5
                                                                              Second-levelcaches                         17
         smallerthanthesumofthetwo64KiBﬁrst-levelcachesmakelittlesense,asreﬂectedin
```

![page 244 image](images/img-244-577.png)

![page 244 image](images/img-244-578.png)

## PDF Page 245

```
Typical Multilevel Caches
• Locality and making the common case fast lead to
  – Split L1$, small for short hit time;
  – Larger, unified L2$, for low miss rate;
  – Still larger, unified L3$; …
• AMD Zen5
  – 32 KB L1I$, 8-way SA; 48 KB L1D$, 12-way SA (per core)
  – 1 MB L2$, 16-way SA (per core)
  – 32–128 MB L3$, 16-way SA (shared)
```

![page 245 image](images/img-245-579.png)

![page 245 image](images/img-245-580.png)

## PDF Page 246

```
Example: Multi-level Caching
• 1.5 memory accesses per instruction
• L1: 40 misses per 1000 memory references
  – 1 cycle hit time
• L2: 20 misses per 1000 memory references
  – 10 cycle hit time
• Main memory: 200 cycle miss penalty
• AMAT? Average stall cycles per instruction?
```

![page 246 image](images/img-246-581.png)

![page 246 image](images/img-246-582.png)

## PDF Page 247

```
Example: L2 Associativity
• Which configuration has lower L1 miss penalty?
• Direct mapped L2:
  – Hit time = 10 CC
  – MR = 25%
• 2-way associative L2:
  – Hit time = 10.1 CC
  – MR = 20%
• L2 MP = 200 CC
```

![page 247 image](images/img-247-583.png)

![page 247 image](images/img-247-584.png)

## PDF Page 248

```
Multi-level Exclusion
• When L2 cannot be made much larger than
  (the sum total of) L1
  – Caching the contents of L1 in L2 is wasteful
  – This leads to high L2 miss rates!
• With multi-level exclusion
  – L1 data is not present in L2
  – L1 miss results in a swap instead of replacement
```

![page 248 image](images/img-248-585.png)

![page 248 image](images/img-248-586.png)

## PDF Page 249

```
Inclusion Policies
• Inclusive
   – Each upper-level cache is a subset of a the lower-level cache
   – I.e., L2 contains everything in L1
• Exclusive
   – Any element in the upper-level cache will not be present in the
     lower-level cache
   – I.e., L2 does not contain anything in L1
• Non-inclusive, non-exclusive (NINE)
   – E.g., L1/L2 may be inclusive, but exclusive of L3
```

![page 249 image](images/img-249-587.png)

![page 249 image](images/img-249-588.png)

## PDF Page 250

```
                                                       togrowthevirtualaddressinfuturemicroprocessors.
                                                            Thephysicaladdresscomingintothecacheisdividedintotwoﬁelds:the
                                                                                                       6
                                                       blockaddressandthe6-bitblockoffset(64¼2 and34þ6¼40).Theblockad

Inclusion vs. Exclusion                                isfurtherdividedintoanaddresstagandcacheindex.Step1showsthisdivi
                                                            Thecacheindexselectsthetagtobetestedtoseeifthedesiredblockis
                                                       cache.Thesizeoftheindexdependsoncachesize,blocksize,andsetas
                                                       tivity.FortheOpteroncachethesetassociativityissettotwo,andwecal

• AMD Opteron used
                                                       theindexasfollows:                              © Elsevier 2025

                                                               Block     1

  exclusive L1, L2
                                               Block address offset                                                  CPU
                                              <25>       <9> <6>                                                    address
                                               Tag       Index                                                       Data Data
                                                                                                                     in   out

• With 2x 64KB L1$,                                              Valid
                                                                 <1>
                                                                         Tag
                                                                         <25>
                                                                                        Data
                                                                                        <64>

  and 1 MB L2
                                             (512            2
                                            blocks)

                                                                   3

  – 1/8 of L2 would be L1
                                                                             =?

                                                             2
                                             (512

    data                                    blocks)

                                                                   3                           2:1 mux
                                                                             =?
                                                                                                  4
                                                                                                                        Victim
                                                                                                                        buffer

                                                                                                           Lower-level memory

                      © 2026  Brett H. Meyer
                         Figure                                             ECSE 425, W-26, Lecture
                                B.5TheorganizationofthedatacacheintheOpteronmicroprocessor.    5 KiB 23
                                                                                                      The64   cacheistwo-w
                          associativewith64-byteblocks.The9-bitindexselectsamong512sets.Thefourstepsofareadhit,shownasc
                          numbersinorderofoccurrence,labelthisorganization.Threebitsoftheblockoffsetjointheindextosupp
```

![page 250 image](images/img-250-589.png)

![page 250 image](images/img-250-590.png)

## PDF Page 251

```
Miss penalty reduction #2
• Prioritizing Reads over Writes
• Serve a read miss before earlier writes finish
• Write buffers complicate this
  – Used with write-through caches and OOO CPUs
  – Causes RAW hazards; must check the buffer
```

![page 251 image](images/img-251-591.png)

![page 251 image](images/img-251-592.png)

## PDF Page 252

```
Write Buffer RAW
• Assume a direct-mapped cache, and addresses 512 and 1024
  map to same set
                SW T0, 512(X0)              ; M[512] ← T0
                LW T1, 1024(X0)             ; T1 ← M[1024]
                LW T2, 512(X0)              ; T2 ← M[512]

   – If the write buffer has not completed store, the wrong value loaded
     into the cache block and R2
• Solution: on read miss, check for match in write buffer
   – No conflict, and memory system is available? Let read miss continue
   – Otherwise (a) wait, or (b) get the value from the buffer
```

![page 252 image](images/img-252-593.png)

![page 252 image](images/img-252-594.png)

## PDF Page 253

```
Hit time reduction                                                                                              B.4 VirtualMemory ■ B-49

• We translate virtual
                                                            Virtual address <64>
                                                                                                                            © Elsevier 2025
                                           Virtual page number <51>                  Page offset <13>

  addresses on every          TLB tag compare address <43> TLB index <8> L1 cache index <7> Block offset <6>

  memory access
                                                                                                                                            To CPU

• Get the TLB off the
                                        TLB tag <43>         TLB data <28>                            L1 cache tag <43>       L1 data <512>

                                                       L1 tag compare address <28>

  critical path
                                                                                                                                            To CPU
                                      =?                                                                 =?

  – Index cache and                                                           Physical address <41>

    translate in parallel                                L2 tag compare address <19> L2 cache index <16> Block offset <6>

                                                                                                                                              To CPU

  – How does this
    constrain cache size?                                                                               L2 cache tag <19>       L2 data <512>

                                                                                              =?
                                                                                                                                  To L1 cache or CPU

                             FigureB.25TheoverallpictureofahypotheticalmemoryhierarchygoingfromvirtualaddresstoL2cache
                              access.Thepagesizeis8KiB.TheTLBisdirectmappedwith256entries.TheL1cacheisadirect-mapped8KiB,andthe
                              L2cacheisadirect-mapped4MiB.Bothuse64-byteblocks.Thevirtualaddressis64bitsandthephysicaladdressis41
```

![page 253 image](images/img-253-595.png)

![page 253 image](images/img-253-596.png)

## PDF Page 254

```
Next Time
• Virtual Memory
```

![page 254 image](images/img-254-597.png)

![page 254 image](images/img-254-598.png)


# Lecture 6
_PDF pages 255–274._

## PDF Page 255

```
ECSE 425 Lecture 6
 Virtual Memory
  H&P Appendix B.4

     © Brett H. Meyer
```

![page 255 image](images/img-255-599.png)

## PDF Page 256

```
This Time
• Virtual memory!
```

![page 256 image](images/img-256-601.png)

![page 256 image](images/img-256-602.png)

## PDF Page 257

```
Why Virtual Memory?
• Problem: memory capacity
  – If a program (or set of programs) becomes too large
    to fit into memory …
• Before virtual memory
  – Programmer divides the program into mutually
    exclusive parts that each fit into main memory
  – Programmer ensures the required data are loaded at
    the appropriate time
```

![page 257 image](images/img-257-603.png)

![page 257 image](images/img-257-604.png)

## PDF Page 258

```
Virtual Memory Basics
• With “virtual memory,” the disk is used as the lowest
  level in the memory hierarchy
  – Main memory stores a subset of pages
  – Pages are moved in and out of memory by the OS
• Program size is then limited by virtual address space
  – The address space is usually much larger than the
    capacity of main memory, or even of the disk
  – E.g. 40-bit addresses => 240 ~ 1 x 1012 addresses
```

![page 258 image](images/img-258-605.png)

![page 258 image](images/img-258-606.png)

## PDF Page 259

```
Other Motivations for Virtual Memory
• Virtual memory facilitates multi-tasking
  – Each program is written to use the entire memory space
  – But many processes share the memory space
  – Virtual memory provides memory protection:
    processes can’t access each others’ memory
• Virtual memory eliminates relocation
  – A program can run anywhere in memory
  – Virtual memory maps addresses generated by the
    compiler to real addresses in memory or on disk
```

![page 259 image](images/img-259-607.png)

![page 259 image](images/img-259-608.png)

## PDF Page 260

```
Cache vs. Virtual Memory
   Parameter           First-level cache             Virtual memory
   Block (page) size   16–128 bytes                  4096–65,536 bytes
   Hit time            1–3 clock cycles              100–200 clock cycles
   Miss penalty        8–200 clock cycles            1M–10M cycles
     (access time)     (6–160 clock cycles)          (800K–8M clock cycles)
     (transfer time)   (2–40 clock cycles)           (200K–2M clock cycles)
   Miss rate           0.1–10%                       0.00001–0.001%
   Address mapping     25–45 bit physical address to 32–64 bit virtual addr to
                       14–20 bit cache address       25–45 bit physical addr
```

![page 260 image](images/img-260-609.png)

![page 260 image](images/img-260-610.png)

## PDF Page 261

```
    memory and secondary storage. Figure B.19 shows the mapping of virtual mem-
    ory to physical memory for a program with four pages.
Mapping Virtual to Physical Addresses
              Virtual                        Physical                                          © Elsevier 2025
             address                         address
                 0         A                    0
              4K           B                   4K              C
              8K           C                   8K
             12K           D                 12K                       Physical
                                             16K               A       main memory
               Virtual memory
                                             20K
                                             24K               B
                                             28K

                                                                            Disk
                                                               D

    Figure B.19 The logical program in its contiguous virtual address space is shown on
    the left. It consists of four pages, A, B, C, and D. The actual location of three of the
```

![page 261 image](images/img-261-611.png)

![page 261 image](images/img-261-612.png)

## PDF Page 262

```
Pages and Segments
• Chunks of memory are called pages or segments                                                                   B.4 Virtual Memory        ■

                                     Page                            Segment
                                                                ■   In addition to acting as the lower-level backing store for main memor
           Size                      Fixed                           Variablesecondary storage is also used for the file system. In fact, the f
                                                                    hierarchy,
                                                                    tem occupies most of secondary storage. It is not normally in the addres
           Words per address         One                             Two (segment and offset)
                                                                 Virtual memory also encompasses several related techniques. Virtua
           Programmer visible?       Invisible to applicationory systems
                                                                  May becanvisible    to
                                                                                be categorized  into two classes: those with fixed-size
                                     programmer                   application
                                                             called               programmer
                                                                     pages, and those with variable-size blocks, called segments. Pages
                                                             ically fixed at 4096 to 8192 bytes, while segment size varies. The largest s
           Replacing a block         Trivial                      Hardon any processor ranges from 216 bytes up to 232 bytes; the s
                                                             supported
                                                             segment is 1 byte. Figure B.21 shows how the two approaches might divid
           Memory use inefficiency   Internal fragmentation       External fragmentation
                                                             and data.
           Efficient disk traffic    Yes                          Notdecision
                                                                 The    alwaysto use paged virtual memory versus segmented virtual m
                                                             affects the processor. Paged addressing has a single fixed-size address divid

• Hybrid approaches                                          page number and offset within a page, analogous to cache addressing. A
                                                                                                                       © Elsevier 2025
   – Paged segments: segments with n pages                                                          Code                       Data

   – Multiple page sizes: e.g., from 1 KB to 4 MB                                Paging

                                                                           Segmentation

                                        © 2026 Brett H. MeyerFigure B.21 Example of howECSE  425,
                                                                                        paging andW-26,        divide a 8
                                                                                                        Lecture 6
                                                                                                  segmentation          program.
```

![page 262 image](images/img-262-613.png)

![page 262 image](images/img-262-614.png)

## PDF Page 263

```
Four Memory Hierarchy Questions, rev. 2
• Q1: Block placement
   – Miss penalty is huge! (1M to 10M cycles)
   – Virtual memory is fully associative
• Q2: Block identification
   – Translate from virtual addresses to physical addresses
   – The mapping is stored in the page table
   – The page table is stored in main memory
   – Optimize address translation for the common case
```

![page 263 image](images/img-263-615.png)

![page 263 image](images/img-263-616.png)

## PDF Page 264

```
Four Memory Hierarchy Questions, rev. 2
• Q3: Block replacement
  – Minimize page faults with LRU replacement
     • Set the “use bit” when a page is accessed
     • OS periodically clears them
     • On replacement, find a page without the “use bit” set
• Q4: Write strategy
  – Avoid writing to disk whenever possible
  – Always use write-back (write-through is too slow)
  – Set the “dirty bit” when a page is modified
```

![page 264 image](images/img-264-617.png)

![page 264 image](images/img-264-618.png)

## PDF Page 265

```
Address Translation
• Virtual addresses map to physical addresses
  – Page offset is concatenatedB.4toVirtual
                                     theMemory
                                            page PA
                                                 B-45                               ■

  – Segment offset is added to the segment PA
                            Virtual address

                 Virtual page number     Page offset

                                                                         Main
                                                                        memory

                                 Page
                                 table           Physical address

                                                                                                        © Elsevier 2025

           Figure B.23 The mapping of a virtual address to a physical address via a page table.
```

![page 265 image](images/img-265-619.png)

![page 265 image](images/img-265-620.png)

## PDF Page 266

```
Page Tables
• Page tables store the translation from VA to PA
  – Indexed by the virtual page number
• Page tables are stored in main memory
  – And can therefore be in the cache
• Each process gets its own page table
• Page tables can be large
  – E.g.: 32-bit VA, 4KB pages, 4 bytes per PTE
  – Resulting page table is 232/212 × 22 = 222 or 4MB
```

![page 266 image](images/img-266-621.png)

![page 266 image](images/img-266-622.png)

## PDF Page 267

```
Fast Address Translation
• Every LW requires two memory accesses
   – One to read the page table to get the physical address
   – One to get the data
   – Expensive!
• Principle of locality:
   – Consecutive accesses are likely to the same page
   – Why recalculate the address translation every time?
• Solution → cache recent translations
   – Use a translation look-aside buffer (TLB)
```

![page 267 image](images/img-267-623.png)

![page 267 image](images/img-267-624.png)

## PDF Page 268

```
Translation Lookaside Buffers (TLB)
• Just like a cache
   – Tag: a portion of the virtual address
   – Data: physical page number B.4 Virtual Memory B-47                                       ■

   – Other utility fields: protection, valid, use, and dirty
              Virtual page   Page
                number       offset
                  <36>       <12>

                                 <1>       <1><1> <36>        <28>
                      1      2    V R/W U/S D A Tag      Physical address

                                                                             (Low-order 12 bits
                                                                             of address)
                                                                             <12>
                                                                                                 40-bit
                                                 3          40:1 mux                        4    physical
                                                                                <28>
                                                                                                 address
                                                                  (High-order 28 bits of address)

                                          © 2026 Brett H. Meyer
            Figure B.24 Operation of the Opteron data TLB during address translation. TheECSE  425, W-26, Lecture 6
                                                                                             four
                                                                                                                      14
            steps of a TLB hit are shown as circled numbers. This TLB has 40 entries. Section B.5
```

![page 268 image](images/img-268-625.png)

![page 268 image](images/img-268-626.png)

## PDF Page 269

```
Translation Lookaside Buffers (TLB)
• Split L1? Two TLBs
• TLB sits between the CPU and L1$
  – On the critical path
  – TLB speed influences cycle time
```

![page 269 image](images/img-269-627.png)

![page 269 image](images/img-269-628.png)

## PDF Page 270

```
Hit Time Reduction
• Caches can be tagged and indexed using virtual
  or physical addresses
• Avoiding address translation while indexing
  cache reduces hit time
  – Take the TLB off the critical path!
• Hits are much more common than misses, so
  – Use virtual addresses for caches
  – Save on address translation time
```

![page 270 image](images/img-270-629.png)

![page 270 image](images/img-270-630.png)

## PDF Page 271

```
Virtually Indexed, Physically Tagged
• Index into cache using part of the page offset
• While indexing, perform translation to match the
  tag with the physical address
• Limits the size of direct-mapped caches
  – Low-order bits must be equal in both VA and PA
  – Cache must be no bigger than the page size
  – Adding associativity allows caches to be larger (AMD
    uses a 8- and 12-way L1I$ and L1D$)
```

![page 271 image](images/img-271-631.png)

![page 271 image](images/img-271-632.png)

## PDF Page 272

```
Why Not Virtually Indexed Caches?
• Memory protection must be enforced for every
  cache access
  – This is usually done in the TLB
  – Copy protection bits into the cache on TLB miss
• If we cache using virtual addresses, cache must
  be flushed on every OS context switch
  – Because different processes have different mappings
    of physical addresses to virtual addresses
```

![page 272 image](images/img-272-633.png)

![page 272 image](images/img-272-634.png)

## PDF Page 273

```
Example Memory Hierarchy                                                                                         B.4 VirtualMemory ■ B-49

• Page size: 8 KB
                                                             Virtual address <64>
                                                                                                                             © Elsevier 2025
                                            Virtual page number <51>                  Page offset <13>

• TLB: 256 entries,            TLB tag compare address <43> TLB index <8> L1 cache index <7> Block offset <6>

  direct-mapped                                                                                                                              To CPU

• L1: Virtually indexed,
                                         TLB tag <43>         TLB data <28>                            L1 cache tag <43>       L1 data <512>

  physically tagged                    =?
                                                        L1 tag compare address <28>
                                                                                                          =?
                                                                                                                                             To CPU

   – DM, 8 KB, 64 B blocks                                                     Physical address <41>

• L2: Physically indexed                                  L2 tag compare address <19> L2 cache index <16> Block offset <6>

                                                                                                                                               To CPU

  and tagged
   – DM, 4 MB, 64 B blocks                                                                               L2 cache tag <19>       L2 data <512>

                                                                                               =?
                                                                                                                                   To L1 cache or CPU

                              FigureB.25TheoverallpictureofahypotheticalmemoryhierarchygoingfromvirtualaddresstoL2cache
                               access.Thepagesizeis8KiB.TheTLBisdirectmappedwith256entries.TheL1cacheisadirect-mapped8KiB,andthe
                               L2cacheisadirect-mapped4MiB.Bothuse64-byteblocks.Thevirtualaddressis64bitsandthephysicaladdressis41
```

![page 273 image](images/img-273-635.png)

![page 273 image](images/img-273-636.png)

## PDF Page 274

```
Next Time
• Pipelining!
```

![page 274 image](images/img-274-637.png)

![page 274 image](images/img-274-638.png)


# Lecture 7
_PDF pages 275–354._

## PDF Page 275

```
ECSE 425 Lecture 7
    Pipelining
  H&P Appendix C

    © Brett H. Meyer
```

![page 275 image](images/img-275-639.png)

## PDF Page 276

```
This Time
• Pipelining refresher
• Pipeline hazards
```

![page 276 image](images/img-276-641.png)

## PDF Page 277

```
                                                  Time (in clock cycles)

 Recall: Pipelining!                              CC 1         CC 2        CC 3       CC 4         CC 5                                               CC 6          CC 7
                                                                                                                                                       Time (in clock cycles)
                                                                                                                                                                                 CC 8   CC 9

      Program execution order (in instructions)
                                                                                                                                                      CC 1          CC 2        CC 3    CC 4    CC 5                                               CC 6          CC 7         CC 8        CC
                                                   IM                       ALU                                                                                                                                                                     Time (in clock cycles)

                                                                                                          Program execution order (in instructions)
                                                               Reg                     DM          Reg

 • Consider executing multiple instructions:                                                                                                           IM           Reg           ALU   DM      Reg
                                                                                                                                                                                                                                                   CC 1          CC 2        CC 3         CC

                                                                                                                                                                                                       Program execution order (in instructions)
                                                                                                                                                                                                                                                                        © Elsevier 2025
Instruction 1                                                   IM         Reg           ALU        DM                                                Reg                                                                                           IM           Reg           ALU        DM

                                                                                                                                                                                          ALU
Instruction 2                                                                                                                                                        IM          Reg            DM                                                 Reg

Instruction 3                                                              IM          Reg          ALU                                               DM            Reg                                                                                           IM          Reg

                                                                                                                                                                                                 ALU
 • With a single- or multi-cycle processor
                                                                                                                                                                                 IM     Reg                                                        DM            Reg

                                                                                        IM         Reg                                                 ALU          DM          Reg
                                                                                                                                                                                                                                                                              IM          Re

                                             – You wait for one instruction to finish before starting a new one                                                                          IM     Reg                                                 ALU          DM          Reg

                                               ⇒ Inefficient                                        IM                                                Reg              ALU        DM    Reg
                                                                                                                                                                                                                                                                                           IM

 • Pipelining overlaps multiple instructions in execution                                                                                                                                                                                                           ALU
                                                                                                                                                                                                IM                                                 Reg                         DM         Reg
        FigureC.2Thepipelinecanbethoughtofasaseriesofdatapathsshiftedintime.Thisﬁgureshowstheoverlap
        amongthepartsofthedatapath,withclockcycle5(CC5)showingthesteady-statesituation.Becausetheregister

                                             – Taking advantage of parallelism among steps (stages) needed
        ﬁleisusedasasourceintheIDstageandasadestinationintheWBstage,itappearstwice.Weshowthatitisread
                                                                            FigureC.2Thepipelinecanbethoughtofasaseriesofdatapathsshiftedintime.Thisﬁgureshowstheoverla
        inonepartofthestageandwritteninanotherbyusingasolidline,ontherightorleft,respectively,andadashed
                                                                            amongthepartsofthedatapath,withclockcycle5(CC5)showingthesteady-statesituation.Becausetheregiste

                                               to execute instructions
        lineontheotherside.TheabbreviationIMisusedforinstructionmemory,DMfordatamemory,andCCforclock
                                                                            ﬁleisusedasasourceintheIDstageandasadestinationintheWBstage,itappearstwice.Weshowthatitisrea
        cycle.                                                                                                                                  FigureC.2Thepipelinecanbethoughtofasa
                                                                            inonepartofthestageandwritteninanotherbyusingasolidline,ontherightorleft,respectively,andadashe
                                                                                                                                                amongthepartsofthedatapath,withclockcyc
                                                                            lineontheotherside.TheabbreviationIMisusedforinstructionmemory,DMfordatamemory,andCCforcloc
                                      see,themajorfunctionalunitsareused   indifferentcycles, andhence  overlapping                ﬁleisusedasasourceintheIDstageandasad
                                                                            cycle.
                                      theexecutionofmultipleinstructionsintroducesrelativelyfewconﬂicts.Thereare                     inonepartofthestageandwritteninanother
                                                                                                                                                lineontheotherside.TheabbreviationIMisus
                                      threeobservationsonwhichthisfactrests.                         see,themajorfunctionalunitsare used indifferent
                                                                               © 2026 Brett H. Meyer                                         ECSE   425,
                                                                                                                                                cycle.
                                                                            First,weuseseparateinstructionanddatamemories,whichwewouldtypi-     W-26,cycles,
                                                                                                                                                                    Lecture and
                                                                                                                                                                               7henceoverlappin
                                                                                                                                                                                        3
                                                                                                                                    theexecutionofmultipleinstructionsintroducesrelativelyfewconﬂicts.Therear
```

![page 277 image](images/img-277-643.png)

## PDF Page 278

```
Pipelining Basics                                                                                                                             C.1 In

• Instructions go through                                                        Time (in clock cycles)

  stages in program order                                                        CC 1         CC 2        CC 3   CC 4    CC 5   © Elsevier
                                                                                                                                  CC 6     2025
                                                                                                                                             CC 7

                                     Program execution order (in instructions)
   – Fetch, decode, execute,                                                      IM          Reg          ALU   DM      Reg

      memory, write-back
• Each stage works on                                                                          IM         Reg      ALU   DM        Reg

  different instructions
                                                                                                          IM     Reg      ALU      DM       Reg

   – n pipeline stages ⇒ n
      concurrent instructions!                                                                                    IM     Reg       ALU       DM

                                                                                                                         IM       Reg          ALU

                          © 2026 Brett H. Meyer
                                   Figure                                  ECSE
                                         C.2Thepipelinecanbethoughtofas   425,ofW-26,
                                                                              aseries         Lecture
                                                                                         datapaths              4 Thisﬁg
                                                                                                          7 intime.
                                                                                                    shifted
```

![page 278 image](images/img-278-645.png)

## PDF Page 279

```
                                                      &*+,-./,&0*+ /50/6 /7/5(+ +(/0*8+
Ideal Pipelining                 !"# %&'( =
                                                        1-02-3'
                                                                  4            4
                                                                    &*+,-./,&0* /50/6 /7/5(

• Pipelining increases instruction throughput
                            !"#$ &$' "()*'+,*"-( -( +(&"&$/"($0 123
   !"#$ &$' "()*'+,*"-( =
                                  4+#5$' -6 &"&$/"($ )*78$)

• This can be viewed as reducing cycles per instruction
  – Relative to a multi-cycle implementation
• Or as reducing cycle time
• Can we add pipeline stages indefinitely and reduce
  average time per instruction to zero?
```

![page 279 image](images/img-279-647.png)

## PDF Page 280

```
Ideal Pipelining                                                                                                                            C.1 Introduction ■ C

• Ideally, all stages have the same (balanced) delay
                                                              Time (in clock cycles)

• What happens to CT if they do not?                          CC 1         CC 2        CC 3           CC 4            CC 5   CC 6         CC 7           CC 8       CC

                  Program execution order (in instructions)
© Elsevier 2025
                                                               IM          Reg          ALU            DM             Reg

                                                                            IM         Reg               ALU          DM     Reg

                                                                                       IM              Reg             ALU   DM           Reg
```

![page 280 image](images/img-280-649.png)

## PDF Page 281

```
Ideal Pipelining
• Ideally, all stages have the same (balanced) delay
  – If they don’t, the longest stage determines CT
• Ideally, throughput increases by n when
  employing n pipeline stages
```

![page 281 image](images/img-281-651.png)

## PDF Page 282

```
Realistic Pipelining
• Pipelining introduces circuit overhead
   – Pipeline registers add delay
   – Pipeline stages can’t be balanced perfectly
• Hazards stall instructions in the pipeline
   – Structural: instructions may contend for resources
   – Data: instructions may depend on each other for inputs
   – Control: the current instruction may determine the next
• Pipelining increases memory traffic
```

![page 282 image](images/img-282-653.png)

## PDF Page 283

```
Multi-cycle Datapath
© Elsevier 2021
```

![page 283 image](images/img-283-655.png)

![page 283 image](images/img-283-657.png)

## PDF Page 284

```
    Pipelining Adds Registers Between Stages
    © Elsevier 2021

gure 4.37 The pipelined version of the datapath
                                           © 2026in Figure
                                                  Brett H.    4.35. The pipeline ECSE
                                                           Meyer                 registers,  in color,
                                                                                      425, W-26,        separate
                                                                                                 Lecture 7  10   ea
```

![page 284 image](images/img-284-658.png)

![page 284 image](images/img-284-660.png)

## PDF Page 285

```
Pipelining LW: Instruction Fetch
© Elsevier 2021
```

![page 285 image](images/img-285-661.png)

![page 285 image](images/img-285-663.png)

## PDF Page 286

```
Pipelining LW: Instruction Decode
© Elsevier 2021
```

![page 286 image](images/img-286-664.png)

![page 286 image](images/img-286-666.png)

## PDF Page 287

```
Pipelining LW: Execution
© Elsevier 2021
```

![page 287 image](images/img-287-667.png)

![page 287 image](images/img-287-669.png)

## PDF Page 288

```
Pipelining LW: Memory
© Elsevier 2021
```

![page 288 image](images/img-288-670.png)

![page 288 image](images/img-288-672.png)

## PDF Page 289

```
Pipelining LW: Write-back
© Elsevier 2021
```

![page 289 image](images/img-289-673.png)

![page 289 image](images/img-289-675.png)

## PDF Page 290

```
 Wait, there’s a problem here
 • Can we pipeline multiple instructions if the write
   register in IF/ID addresses the RF in WB?
                                                                                              © Elsevier 2021

Figure 4.40 MEM and WB: The fourth and ©fifth
                                          2026pipe
                                               Brett H. Meyer of a load instruction,
                                                     stages                   ECSE 425,highlighting
                                                                                        W-26, Lecture 7 the16
                                                                                                            portio
```

![page 290 image](images/img-290-676.png)

![page 290 image](images/img-290-678.png)

## PDF Page 291

```
Corrected LW Pipeline
                                                         © Elsevier 2021
```

![page 291 image](images/img-291-679.png)

![page 291 image](images/img-291-681.png)

## PDF Page 292

```
Pipelined Datapath with Control
                                                         © Elsevier 2021
```

![page 292 image](images/img-292-682.png)

![page 292 image](images/img-292-684.png)

## PDF Page 293

```
Supporting Pipelining
• Pipeline registers increase area and power
   – Control signals must flow with instructions
   – Also required to store intermediate results
• Pipelining may require more RF bandwidth
   – Write registers (WB) in the first half of the clock cycle
   – Read registers (ID) in the second half of the clock cycle
• Pipelining requires more memory bandwidth
   – Simultaneously fetch instructions (IF), and access data (MEM)
   – Thus, separate L1 caches (Harvard architecture)
```

![page 293 image](images/img-293-685.png)

## PDF Page 294

```
Pipelining Performance Issues
• Ideal pipelining:
   – n stages ⇒ n times more throughput
• Realistic pipelining: instruction latency increases
   – Pipeline registers: setup time and propagation delay
   – Clock skew: delay between clock arriving at two different
     registers
• Pipeline length is limited by overhead, imbalance
   – If CT = skew + register delay ⇒ no useful time
   – Work can’t be divided evenly among all stages
```

![page 294 image](images/img-294-687.png)

## PDF Page 295

```
Example: Pipelined Processor Performance
• Unpipelined processor:
  – 4 GHz clock (0.25 ns clock cycle)
  – 4 cycles for ALU operations (40%) and branches (20%)
  – 5 cycles for memory operations (40%)
• Ideal pipelined processor:
  – CPI of 1
  – 0.1 ns clock cycle overhead due to skew and setup time
• How much speedup do we gain from pipelining?
```

![page 295 image](images/img-295-689.png)

## PDF Page 296

```
Pipeline Hazards
• Relationships between instruction can result in
  hazards that temporarily stall execution
  – This only matters when two such instructions are in
    the pipeline at the same time
• Hazards come in three flavors
  – Structural
  – Data
  – Control
```

![page 296 image](images/img-296-691.png)

## PDF Page 297

```
Structural Hazards
• Structural hazards occur when there is
  contention for a shared resource
  – E.g., two instructions accessing memory
  – E.g., two instructions accessing the register file
• Pipelining stalls while instructions take turns
• Mitigated by replicating or increasing access to
  the shared resource
```

![page 297 image](images/img-297-693.png)

## PDF Page 298

```
Data Hazards
• If instruction A consumes the result of instruction
  B, pipelining stalls while A waits for B to finish
• Mitigated by
  – E.g., forwarding results
  – E.g., re-ordering instructions
```

![page 298 image](images/img-298-695.png)

## PDF Page 299

```
Control Hazards
• If branches are not be resolved before the
  execute stage
  – Two additional instructions are fetched
  – They might not be executed
• Pipelining stalls if the branch is taken and the
  pipeline must be flushed
```

![page 299 image](images/img-299-697.png)

## PDF Page 300

```
The implications of (not) stalling
                                                           © Elsevier 2021
```

![page 300 image](images/img-300-699.png)

![page 300 image](images/img-300-701.png)

## PDF Page 301

```
Performance with(out) Pipelining
• Assume that pipelining does not change IC

              '()!"#$#%&$"%' ⋅ '+!"#$#%&$"%'
    !"##$%" =
                '()#$#%&$"%' ⋅ '+#$#%&$"%'
              '()!"#$#%&$"%' '+!"#$#%&$"%'
    !"##$%" =                ⋅
               '()#$#%&$"%'     '+#$#%&$"%'
```

![page 301 image](images/img-301-702.png)

## PDF Page 302

```
Performance with(out) Pipelining
"#$!"!#$"%#& = "#$"&#'$ + #'()*'+) -./** 010*)- ()2 '+-.230.'4+
"#$!"!#$"%#& = 1 + #'()*'+) -./** 010*)- ()2 '+-.230.'4+

• Often, we can assume that
       '()!"#$#%&$"%' = (,"#-,.# $#"0ℎ .
• Therefore,
                                   9               >@!"#$#%&$"%'
             !"##$%" = :;<=><? ⋅ >@
                                                      #$#%&$"%'
```

![page 302 image](images/img-302-704.png)

## PDF Page 303

```
Structural Hazards
• When a processor is designed for pipelining,
  structural hazards are easily mitigated
• Two memory accesses in IF and MEM?
  – Split memory interface, with I$ and D$
• Performance improves, too, beyond avoiding just
  avoiding the hazard
```

![page 303 image](images/img-303-706.png)

## PDF Page 304

```
                   stability
Structural Hazards
                • Multiported SRAM isolates reads fro
• Two register files accesses in ID and WB?
   – Add ports
                • Single-ended bitlines save area
• This is costly, but a price
  worth paying
   – Superscalar processors’ RFs
     have many ports!
   – Many ports means many
     simultaneous operations
           Approved versions of
           the Signature
           There are two approved ver-
           sions of the signature. These
           should preferably appear in red,
           but could alternatively
           appear in black, grey, or
           white, if necessary.

           Version 1
           Version 1 in red is the pre-
           ferred version and should
           be used whenever possible.
           This version appears on the
                                              © 2026 Brett H. Meyer     ECSE 425,
                                                                      © 2016      W-26,
                                                                             Harris,    Lecture 7
                                                                                     Meyer          30
```

![page 304 image](images/img-304-708.png)

![page 304 image](images/img-304-710.png)

## PDF Page 305

```
Data Hazards
• Data hazards occur when instructions need a
  result before it is ready                                  © Elsevier 2021

• E.g.:
  sub   x2, x1, x3
  and   x12, x2, x5
  or    x13, x6, x2
  add   x14, x2, x2
  sw    x15, 100(x2)
```

![page 305 image](images/img-305-711.png)

![page 305 image](images/img-305-713.png)

## PDF Page 306

```
Mitigating Data Hazards
• The result of sub is ready (produced) at the end
  of CC 3
• This result (dependency) is needed (consumed)
  in the EX stage of subsequent instructions
• What is the pipeline to do?
  – Stall: wait for the register to be updated in CC 5
  – Forward: add circuitry and control to avoid stalling
```

![page 306 image](images/img-306-714.png)

## PDF Page 307

```
Forwarding
• When does and need x2?                                      © Elsevier 2021

  – The start of CC 4
  – We can forward from
    EX/MEM
• or?
• add?
• sw?
```

![page 307 image](images/img-307-716.png)

![page 307 image](images/img-307-718.png)

## PDF Page 308

```
Forwarding
                                                      © Elsevier 2021
```

![page 308 image](images/img-308-719.png)

![page 308 image](images/img-308-721.png)

## PDF Page 309

```
Sometimes Stalling is Inevitable
• Even with forwarding logic, lw can stall the pipeline
                                                      © Elsevier 2021
• E.g.:
  lw    x2, 20(x1)
  and x4, x2, x5
  or    x8, x2, x6
  add x9, x4, x2
  sub x1, x6, x7
```

![page 309 image](images/img-309-722.png)

![page 309 image](images/img-309-724.png)

## PDF Page 310

```
Stores have additional possible hazards
• ALU operations produce results and consume
  dependencies in EX
  – E.g., sub, and, etc
  – lw and sw also use the ALU for address calculation
• sw needs (consumes) data, too, but not until MEM
• E.g.:
  add   x2, x3, x4
  sw    x2, 20(x1)
• Here, add forwards to sw from MEM/WB to MEM
```

![page 310 image](images/img-310-725.png)

## PDF Page 311

```
How does stalling work?
                                                         © Elsevier 2021
```

![page 311 image](images/img-311-727.png)

![page 311 image](images/img-311-729.png)

## PDF Page 312

```
Static Scheduling for Stall Avoidance
• This code stalls                • This code doesn’t!
  lw     x2, 20(x1)                 lw     x2, 20(x1)
  stall                             sub x1, x6, x7
  and x4, x2, x5                    and x4, x2, x5
  or     x8, x2, x6                 or     x8, x2, x6
  add x9, x4, x2                    add x9, x4, x2
  sub x1, x6, x7
```

![page 312 image](images/img-312-730.png)

## PDF Page 313

```
Branching
• ID: the CPU determines an instruction is a branch
• EX: the CPU determines taken/not taken
• EX: the CPU calculates
  the target address
• MEM: PC is updated if
  the branch is taken

                                © Elsevier 2021
```

![page 313 image](images/img-313-732.png)

![page 313 image](images/img-313-734.png)

## PDF Page 314

```
Control Hazards
• What happens to the pipeline when a branch is
  taken?

          © Elsevier 2021
```

![page 314 image](images/img-314-735.png)

![page 314 image](images/img-314-737.png)

## PDF Page 315

```
Control Hazards
• The IF stage consumes branch outcomes
• The distance between result production (MEM)
  and consumption (IF) is substantial
  – As a result, control hazards can cause greater
    performance loss than data hazards
  – In this case, work on three instructions may be lost
```

![page 315 image](images/img-315-738.png)

## PDF Page 316

```
Control Hazards
                                                        © Elsevier 2021
```

![page 316 image](images/img-316-740.png)

![page 316 image](images/img-316-742.png)

## PDF Page 317

```
Branch Performance Penalty
• Waiting until MEM to update PC is costly
  – A three cycle delay for each taken branch!
  – What is the resulting performance loss?
• Assuming an ideal CPI of 1 pipeline speedup is

                           (
!"##$%" =
          1 + +,-(.ℎ 1,#2%#(.3 ⋅ +,-(.ℎ 4#(-563
```

![page 317 image](images/img-317-743.png)

## PDF Page 318

```
Example: Branch Performance Penalty
• What is the speedup with a three-cycle branch
  penalty assuming the following frequencies:
  – Unconditional branch: 4%
  – Conditional branch, untaken: 6%
  – Conditional branch, taken: 10%
• Assume that untaken branches do not stall the
  pipeline (keep on fetching, keep on fetching …)
```

![page 318 image](images/img-318-745.png)

## PDF Page 319

```
Reducing Branch Penalties
• Waiting until MEM to update PC is costly!
  – What if we … didn’t?
• Two orthogonal strategies to reduce the penalty
  – Move branch resolution earlier in the pipeline
  – Predict branch direction before resolution completes
```

![page 319 image](images/img-319-747.png)

## PDF Page 320

```
Resolving Branches in ID
                                                       © Elsevier 2021
```

![page 320 image](images/img-320-749.png)

![page 320 image](images/img-320-751.png)

## PDF Page 321

```
Simplest solution: freeze and fetch
• Calculate branch target, compare operands, in ID
  – Comparison in ID requires new forwarding paths
• IF/ID set to nop                                                 © Elsevier 2021

  – IF fetches with new
    PC, taken or not
• The penalty is
  reduced to 1 cycle
• What is the
  speedup?
```

![page 321 image](images/img-321-752.png)

![page 321 image](images/img-321-754.png)

## PDF Page 322

```
Alternatively, predict not-taken
• Freezing the pipeline has a fixed cost
• Predicting not-taken can do better
                               C.2 TheMajorHurdleofPipeliningdPipelineHazards ■ C-19

                                                                                                              © Elsevier 2025
• What is the      C-20 ■ AppendixCPipelining:BasicandIntermediateConcepts

  speedup?
                   FigureC.9Abranchcausesaone-cyclestallintheﬁve-stagepipeline.Thein-
                   structionafterthebranchisfetched,buttheinstructionisignored,andthefetchis
                   restartedoncethebranchtargetisknown.Itisprobablyobviousthatifthebranchis
                   nottaken,thesecondIFforbranchsuccessorisredundant.Thiswillbeaddressed
                   shortly.

                   lookathardware-basedschemesthatdynamicallypredictbranchbehavior,and
                   Chapter3looksatmorepowerfulhardwaretechniquesfordynamicbranch
                   prediction.
                       Thesimplestschemetohandlebranchesistofreezeorﬂushthepipeline,hold-
                   ingordeletinganyinstructionsafterthebranchuntilthebranchdestinationis
                   known.Theattractivenessofthissolutionliesprimarilyinitssimplicityboth
                   forhardwareandsoftware.Itisthesolutionusedearlierinthepipelineshown
                            ©  2026 Brett H.
                   inFigureC.9.
                   Figure                       Meyer
                                  Inthiscase,thebranchpenaltyisﬁxedand
                          C.10The predicted-not-taken                             ECSE   425,  W-26,
                                                                               cannotbereducedby
                                                         schemeandthepipelinesequence  whenthe      Lecture
                                                                                                       branchis    7 (top)
                                                                                                                 untaken  48and
```

![page 322 image](images/img-322-755.png)

## PDF Page 323

```
Or, predict taken!
• Fetch and begin executing target instruction
  – This only makes sense in pipelines that calculate
    target addresses before branch conditions
    (Recall: we must balance pipeline stages!)
```

![page 323 image](images/img-323-757.png)

## PDF Page 324

```
¿Porque no los dos?
• A hybrid approach is possible
  – Backward branches: predict taken (loops)
  – Forward branches: predict not-taken (if-else)
• Make the common case fast!
  – Compilers should organize code so the most common
    path benefits from the implemented scheme
```

![page 324 image](images/img-324-759.png)

## PDF Page 325

```
Profiling-based Prediction
• Run code, track path frequency for each branch,
  compiler re-orders assembly accordingly                   C.2 TheMajorHurdleofPipeliningdPipelineHazards ■

• FP benchmarks                                                                25%
                                                                                            22%
                                                                                                                          © Elsevier 2025

                                                                                                  18%

  – 9% misprediction on average
                                                                               20%

                                                          Misprediction rate
                                                                                                                                          15%
                                                                               15%

• INT benchmarks
                                                                                      12%                     12%
                                                                                                        11%
                                                                               10%                                               9% 10%

                                                                                                                         5% 6%

  – 15% misprediction on average
                                                                               5%

                                                                               0%

• What is the speedup?
                                                                                    pr es                     li                   c
                                                                                   eq s
                                                                                      n                              du  hy
                                                                                                                          d roea  r
                                                                                 es tott
                                                                                   pres                             do     m dl  2d
                                                                                        so                                      jd
                                                                               co                                         su 2c    p
                                                                                  m    gc c                                      or
                                                                                              Integer                      Floating-point
                                                                                                               Benchmark

                      © 2026 Brett H. Meyer FigureC.14MispredictionrateonSPEC92foraproﬁle-basedpredictor
                                                                     ECSE 425, W-26, Lecture 7         51
```

![page 325 image](images/img-325-761.png)

## PDF Page 326

```
Delayed Branch
• Rather than worry about whether fetched
  instructions execute during branch resolution …
  – Guarantee they do, always!
• If a branch would otherwise induce n stalls
  – Schedule n independent instructions after it instead
• The compiler does this!
  – The branch penalty becomes a function of how often
    appropriate instructions are available for rescheduling
```

![page 326 image](images/img-326-763.png)

## PDF Page 327

```
Delayed Branch
     C-24   ■     Appendix C Pipelining: Basic and Intermediate Concepts

                DADD R1, R2, R3                                              DADD R1, R2, R3
                                              DSUB R4, R5, R6
                if R2 = 0 then                                               if R1 = 0 then

                       Delay slot             DADD R1, R2, R3                        Delay slot

                                              if R1 = 0 then                      OR R7, R8, R9

                                                     Delay slot              DSUB R4, R5, R6

                  becomes                      becomes                         becomes

                                               DSUB R4, R5, R6               DADD R1, R2, R3

                 if R2 = 0 then                                              if R1 = 0 then

                    DADD R1, R2, R3           DADD R1, R2, R3                     OR R7, R8, R9

                                              if R1 = 0 then

                                                  DSUB R4, R5, R6            DSUB R4, R5, R6

                     (a) From before              (b) From target               (c) From fall-through   © Elsevier 2012

     Figure C.14 Scheduling the branch delay ©  2026
                                             slot. TheBrett H. in
                                                       top box Meyer                            ECSE
                                                                  each pair shows the code before     425, W-26,
                                                                                                  scheduling; the Lecture 7   53
```

![page 327 image](images/img-327-765.png)

## PDF Page 328

```
Interrupts are a challenge for pipelining
• What is an interrupt?
  – An event that pauses normal software execution to
    execute event-handling code
• Interrupts are external events
  – E.g., caused by I/O devices such as timers
• Exceptions are internal events
  – Raised by software, e.g., DIV/0, or page faults
```

![page 328 image](images/img-328-767.png)

## PDF Page 329

```
Sources of Interrupts and Exceptions
•   Try-throw-catch pattern
•   I/O device requests
•   Integer arithmetic overflow or FP arithmetic anomaly
•   Misaligned memory accesses
•   Memory protection violations or page faults
•   Invocation of OS service from user program
•   Breakpoints and tracing instruction execution
•   Undefined/unimplemented instructions
•   Hardware malfunctions
•   Power reset or failure
```

![page 329 image](images/img-329-769.png)

## PDF Page 330

```
Characteristics of Exceptions
• Synchronous vs. asynchronous
   – Always occur at the same place and data, or at random
• User requested vs. coerced
   – Pre-programmed by the user, or caused by external event
• Maskable vs. non-maskable
   – Hardware can be programmed to ignore, or not
• Within vs. between instructions
   – Within: prevents current instruction from completing
• Resume vs. terminate
   – CPU can restart where it was interrupted after service, or not
```

![page 330 image](images/img-330-771.png)

## PDF Page 331

```
Characteristics of Exceptions
                                               C.4 WhatMakesPipeliningHardtoImplement? ■ C-41

                                                                                                             © Elsevier 2025
    FigureC.26Fivecategoriesareusedtodeﬁnewhatactionsareneededforthedifferentexceptiontypes.
```

![page 331 image](images/img-331-773.png)

## PDF Page 332

```
What makes exceptions challenging?
• The hardest case: within, and resume
  – E.g., a page fault!
• Hardware must
  – Safely shut down the pipeline
  – Call exception handling routines
  – Restart the pipeline in the same state as when it was
    interrupted
```

![page 332 image](images/img-332-775.png)

## PDF Page 333

```
Saving Pipeling State
• Insert a trap instruction into the pipeline
   – Cause the CPU to switch to an exception handling routine
   – Turn off all the writes for the faulting instruction and those
     that follow but not for those that precede
      • Preceding instructions can complete as if nothing happened
      • Those after (a) must not modify state, (b) must be re-executed
• Save the PC and any other registers or state
   – Save PC of the faulty instruction, or
   – Save PC of the first instruction after the last to complete
• Exception handling then takes control
```

![page 333 image](images/img-333-777.png)

## PDF Page 334

```
Exceptions and Floating-point Operations
• Floating point operations …
   – can take unpredictable number of clock cycles, and
   – often complete out of order
• “Imprecise” exception mode
   – Boosts performance when using floating point ops
   – Can be >10x faster by allowing more instruction overlapping
   – Exceptions may cause program termination
• Precise exceptions are often required
   – Supporting interrupt-driven interaction with I/O
   – To accommodate virtual memory
```

![page 334 image](images/img-334-779.png)

## PDF Page 335

```
Simultaneous Exceptions
• Multiple exceptions can occur at the same time
       lw IF        ID        EX           MEM WB
       add          IF        ID           EX MEM WB
• A page fault in MEM can be coincident with an
  arithmetic exception in EX
  – Handle the page fault, restart execution, then address
    the arithmetic exception
```

![page 335 image](images/img-335-781.png)

## PDF Page 336

```
Simultaneous Exceptions
• Exceptions raised by instruction or data memory
  access account for six of eight cases

                                                                         © Elsevier 2025
  FigureC.27ExceptionsthatmayoccurintheRISCVpipeline.Exceptionsraised
```

![page 336 image](images/img-336-783.png)

## PDF Page 337

```
Out-of-order Exceptions
• Exceptions can be raised out of program order
        lw IF       ID        EX           MEM WB
        add         IF        ID           EX MEM WB
• If lw and add each page fault, lw must be handled
  first, though add occurred earlier
• Pipeline registers must track exception status
  – Check status when the instruction enters WB
  – Exceptions can then be processed in program order
```

![page 337 image](images/img-337-785.png)

## PDF Page 338

```
ISA Complications for Exception Handling
• Precise exceptions are straightforward in RISC-V
   – Each instruction has only one result
   – This result is committed the end of instruction execution
• Some ISAs can change state in the middle of an
  instruction’s execution
   – E.g., IA-32 auto-increment addressing modes
• Others make many changes to CPU state
   – E.g., IA-32 string copy movs
• Maintaining precise exceptions requires that these
  changes be reversible
```

![page 338 image](images/img-338-787.png)

## PDF Page 339

```
Multicycle Operations
• FP operations require many more cycles than
                      C-48 ■ AppendixCPipelining:BasicandIntermediateConcepts

  integer operations                                                                 EX              © Elsevier 2025

• The solution: divide the data path                                             Integer unit

  – Integer ALU                                                                      EX

                                                                                  FP/integer

  – FP/integer multiplier
                                                                                   multiply
                                                       IF         ID                                   MEM         WB

                                                                                     EX

  – FP adder                                                                      FP adder

  – FP/integer divider                                                               EX

                                                                                  FP/integer
                                                                                   divider

                                          FigureC.28TheRISCVpipelinewiththreeadditionalunpipelined,ﬂoating-point

                                              functionalunits.Becauseonlyoneinstructionissuesoneveryclockcycle,allin-
```

![page 339 image](images/img-339-789.png)

## PDF Page 340

```
                                                suchasthedivideunit,arefurthersubdividedtoshowthelatencyofthosestages.

FP operations can be pipelined                  Becausetheyarenotcompletestages,onlyoneoperationmaybeactive.Thepipe-
                                                linestructurecanalsobeshownusingthefamiliardiagramsfromearlierintheap-
                                                pendix,asFigureC.31showsforasetofindependentFPoperationsandFPloads
                                                andstores.Naturally,thelongerlatencyoftheFPoperationsincreasesthefre-

• FP multiplication and addition are pipelined here,
                                                quencyofRAWhazardsandresultantstalls,aswewillseelaterinthissection.
                                                    ThestructureofthepipelineinFigureC.30requirestheintroductionofthe
                                                additionalpipelineregisters(e.g.,A1/A2,A2/A3,A3/A4)andthemodiﬁcation
                                                oftheconnectionstothoseregisters.TheID/EXregistermustbeexpandedtocon-

  allowing for more than one in-flight at a timenectIDtoEX,DIV,M1,andA1;wecanrefertotheportionoftheregister

                                                                      Integer unit
                                                                                                                © Elsevier 2025
• FP div is not pipelined                                                 EX

  here, but can be                              M1      M2
                                                               FP/integer multiply
                                                               M3      M4         M5     M6   M7

  – Amdahl’s Law?      IF        ID
                                                                        FP adder
                                                                                                                      MEM       WB

                                                               A1      A2         A3     A4

                                                                    FP/integer divider
                                                                            DIV

                    FigureC.30ApipelinethatsupportsmultipleoutstandingFPoperations.TheFPmultiplierandadderarefully
                    pipelined
                            ©and  have
                                2026    adepth
                                       Brett   H.ofsevenandfourstages,respectively.The
                                                  Meyer                                      FPdivider
                                                                                          ECSE          isnotpipelined,
                                                                                                425, W-26,       Lecturebut
                                                                                                                           7 requires
                                                                                                                                  6624
                    clockcyclestocomplete.ThelatencyininstructionsbetweentheissueofanFPoperationandtheuseoftheresult
```

![page 340 image](images/img-340-791.png)

## PDF Page 341

```
                                                                                      C.5 ExtendingtheRISCVIntegerPipelinetoHandleMulticycleOperations ■ C-49

Pipelining Multicycle Operations                                      FigureC.28TheRISCVpipelinewiththreeadditionalunpipelined,ﬂoating-point,
                                                                                           formorecomplexoperationslarger.Thepenaltyforthefasterclockrateisthus
                                                                      functionalunits.Becauseonlyoneinstructionissuesoneveryclockcycle,allin-
                                                                                           longerlatencyforoperations.
                                                                      structionsgothrough
                                                                      simplyloopwhenthey
                                                                                             thestandardpipelineforintegeroperations.TheFPoperations
                                                                                           FP
                                                                                               TheexamplepipelinestructureinFigureC.29allowsuptofouroutstanding
                                                                                              reach  theEX
                                                                                               adds,seven    stage.After
                                                                                                           outstanding       they
                                                                                                                       FP/integer            andonethe
                                                                                                                                   haveﬁnished
                                                                                                                                  multiplies,            EXstage,
                                                                                                                                                      FPdivide.      they
                                                                                                                                                                 Figure C.30

• Latency
                                                                      proceedtoMEMandWBtocompleteexecution.
                                                                                           shows                                               © Elsevier 2025
                                                                                                  howthispipelinecanbedrawnbyextendingFigure C.28.Therepeat inter-
                                                                                          valisimplementedinFigureC.30byaddingadditionalpipelinestages,whichwill
                                                                                          beseparatedbyadditionalpipelineregisters.Becausetheunitsareindependent,
                                                                                          wenamethestagesdifferently.Thepipelinestagesthattakemultipleclockcycles,

   – How many cycles must
                                                                                          suchasthedivideunit,arefurthersubdividedtoshowthelatencyofthosestages.
                                                                                          Becausetheyarenotcompletestages,onlyoneoperationmaybeactive.Thepipe-
                                                                                          linestructurecanalsobeshownusingthefamiliardiagramsfromearlierintheap-
                                                                                          pendix,asFigureC.31showsforasetofindependentFPoperationsandFPloads

     a consuming instruction
                                                                                          andstores.Naturally,thelongerlatencyoftheFPoperationsincreasesthefre-
                                                                                          quencyofRAWhazardsandresultantstalls,aswewillseelaterinthissection.
                                                                                              ThestructureofthepipelineinFigureC.30requirestheintroductionofthe

     (e.g., in ID) wait?
                                                                                          additionalpipelineregisters(e.g.,A1/A2,A2/A3,A3/A4)andthemodiﬁcation
                                                                                          oftheconnectionstothoseregisters.TheID/EXregistermustbeexpandedtocon-
                                                                      FigureC.29Latenciesandinitiationintervalsforfunctionalunits.
                                                                                          nectIDtoEX,DIV,M1,andA1;wecanrefertotheportionoftheregister

• Initiation interval
                                                                                                                      Integer unit
                                                                      toastoreforthevaluebeingstored,but
                                                                                                                EX
                                                                                                                      notforthebaseaddressregister,willbe
                                                                      onecycleless.Pipelinelatencyisessentiallyequaltoonecyclelessthanthe
                                                                      depthoftheexecutionpipeline,whichisthenumberofstagesfromtheEXstage

   – How many cycles must
                                                                      tothestagethatproducestheresult. Thus,fortheprecedingexamplepipeline,the
                                                                                                      FP/integer multiply
                                                                      numberofstagesinanFPaddisfour,whilethenumberofstagesinanFP
                                                                                            M1   M2   M3     M4       M5   M6    M7
                                                                      multiplyisseven.Toachieveahigherclockrate,designersneedtoputfewer

     the unit wait to start a                                         logiclevelsineachpipestage,whichmakesthenumberofpipestagesrequired
                                                                         IF     ID
                                                                                                                        FP adder
                                                                                                                                                  MEM     WB

     new instruction?
                                                                                                               A1      A2         A3     A4

                   This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)                                       FP/integer divider                                              Copyr
                                                                                                                            DIV

                                                                      FigureC.30ApipelinethatsupportsmultipleoutstandingFPoperations.TheFPmultiplierandadderarefully
                                          © 2026 Brett H.pipelined
                                                           Meyer                                               ECSE 425, W-26, Lecture 7                            67
                                                                   andhaveadepthofsevenandfourstages,respectively.TheFPdividerisnotpipelined,butrequires24
                                                        clockcyclestocomplete.ThelatencyininstructionsbetweentheissueofanFPoperationandtheuseoftheresult
```

![page 341 image](images/img-341-793.png)

## PDF Page 342

```
Multicycle operations cause new hazards
• Structural hazards
  – E.g., divide unit is not pipelined
  – Two instructions could compete to write one register
• New data hazards
  – One instruction (add) fetched after another (mul)
    could write the result register before the earlier one
• As a consequence, more, and longer, stalls!
```

![page 342 image](images/img-342-795.png)

## PDF Page 343

```
Classification of Data Hazards
• Read After Write (RAW)
  – The most common type, and all we’ve seen so far
  – A consumer tries to read before the producer writes

  lw    x2, 20(x1)
  and   x4, x2, x5
```

![page 343 image](images/img-343-797.png)

## PDF Page 344

```
Classification of Data Hazards
• Write After Write (WAW)
  – A later producer tries to write before an earlier producer
  fmul.s f2, f5, f6
  flw        f2, 8(x3)
  – What happens if we don’t stall?
• Note: compilers aren’t supposed to generate two
  writes without an intervening read
  – But we still have to detect this situation!
```

![page 344 image](images/img-344-799.png)

## PDF Page 345

```
Classification of Data Hazards
• Write After Read (WAR)
  – A later producer writes before an earlier consumer
    reads
  – This cannot happen in vanilla RISC-V pipelines
  – It may occur for more complicated systems where
    registers are updated prior to WB
• Read After Read (RAR)? Not a hazard
```

![page 345 image](images/img-345-801.png)

## PDF Page 346

```
Hazards and Forwarding
• What C.5
       hazards         occur in this code sequence?
            ExtendingtheRISCVIntegerPipelinetoHandleMulticycleOperations                            ■     C-51

FigureC.32AtypicalFPcodesequenceshowingthestallsarisingfromRAWhazards.Thelongerpipeline
substantiallyraisesthefrequencyofstallsversustheshallowerintegerpipeline.Eachinstructioninthissequenceis
dependentonthepreviousandproceedsassoonasdataareavailable,whichassumesthepipelinehasfull
bypassingandforwarding.ThefsdmustbestalledanextracyclesothatitsMEMdoesnotconﬂictwiththe
fadd.d.Extrahardwarecouldeasilyhandlethiscase.
```

![page 346 image](images/img-346-803.png)

## PDF Page 347

```
 Hazards and Forwarding
substantiallyraisesthefrequencyofstallsversustheshallowerintegerpipeline.Eachinstructioninthissequenceis
dependentonthepreviousandproceedsassoonasdataareavailable,whichassumesthepipelinehasfull
bypassingandforwarding.ThefsdmustbestalledanextracyclesothatitsMEMdoesnotconﬂictwiththe
fadd.d.Extrahardwarecouldeasilyhandlethiscase.
 • What hazards occur in this code sequence?

FigureC.33Threeinstructionswanttoperformawrite-backtotheFPregisterﬁlesimultaneously,asshownin
clockcycle11.Thisisnottheworstcase,becauseanearlierdivideintheFPunitcouldalsoﬁnishonthesameclock.
Notethatalthoughthefmul.d,fadd.d,andfldareintheMEMstageinclockcycle10,onlythefldactually
usesthememory,sonostructuralhazardexists©forMEM.
                                                    2026 Brett H. Meyer                    ECSE 425, W-26, Lecture 7 73
```

![page 347 image](images/img-347-805.png)

## PDF Page 348

```
Forwarding
• More forwarding is needed in longer pipelines
  – From and of EX/MEM, A4/MEM, M7/MEM, D/MEM,
    MEM/WB
  – To the inputs of the execution units and,
  – To data memory
• Bigger multiplexors!
• More complex control!
```

![page 348 image](images/img-348-807.png)

## PDF Page 349

```
Maintaining Precise Exceptions
• There are further complications with exceptions
   fdiv.s f0, f1, f2
   fadd.s f5, f5, f4
   fsub.s f6, f6, f7
• fdiv.s could cause an imprecise exception
  – fdiv.s has not yet completed
  – fadd.s has completed (out of order), destroying the
    value of f5
```

![page 349 image](images/img-349-809.png)

## PDF Page 350

```
Maintaining Precise Exceptions
• There are four different solutions to this problem
• Imprecise exceptions
  – Whoops, the program crashes
• Buffer results
  – Don’t update the RF until earlier operations complete
  – This is like how general OOO execution works!
```

![page 350 image](images/img-350-811.png)

## PDF Page 351

```
Maintaining Precise Exceptions
• Track instruction completions
  – Save PC values to avoid repeating operations
• Or, a hybrid scheme!
  – Allow instructions to issue from ID and overlap others
    if it is known they won’t cause an exception
```

![page 351 image](images/img-351-813.png)

## PDF Page 352

```
Superpipelining
                                                                                   0.61
                                          0.02
                               su2cor
                                         0.01
                                         0.01
• Subdivide stages 0.00
                   to reduce       clock period further
                        0.10 0.20 0.30 0.40 0.50 0.60 0.70 0.80 0.90 1.00

• E.g., MIPS R4000                      Number of stalls

    – I$ and D$ are pipelined; new accesses can start each cycle
                          Figure C.40 The stalls occurring for the MIPS FP pipeline for five of the SPEC89 FP
                          benchmarks. The total number of stalls per instruction ranges from 0.65 for su2cor to

• Everything we’ve seen generalizes
                          1.21 for doduc, with an average of 0.87. FP result stalls dominate in all cases, with an
                          average of 0.71 stalls per instruction, or 82% of the stalled cycles. Compares generate

    – More hazards, longer delays, more difficult exceptions
                          an average of 0.1 stalls per instruction and are the second largest source. The divide
                          structural hazard is only significant for doduc.
    – But, hopefully higher throughput!
    IF            IS           RF            EX             DF            DS              TC            WB

         Instruction memory       Reg            ALU                 Data memory                       Reg
```

![page 352 image](images/img-352-815.png)

## PDF Page 353

```
RS4000 Branch Prediction Performance
• Branch targets are calculated RF; conditions, in EX
• What’s the speedup with 90, 95, 99% correct
  prediction?
   – Unconditional branch: 4%
   – Conditional branch, untaken: 6%
   – Conditional branch, taken: 10%
                                                       Penalties
           Scheme              Unconditional           Untaken Taken
           Predicted-taken               2               3       2
           Predicted-untaken             2               0       3
```

![page 353 image](images/img-353-817.png)

## PDF Page 354

```
Next Time
• Instruction-level parallelism!
```

![page 354 image](images/img-354-819.png)


# Lecture 8
_PDF pages 355–410._

## PDF Page 355

```
                                ECSE 425 Lecture 8
                           Instruction-level Parallelism
                                   H&P Chapter 3
he Signature,
 Arms, or Shield
cations
 tant that the full
y signature (the shield
 ordmark) appear on
                                    © Brett H. Meyer
cover of brochures, fly-
s, newsletters, and
```

## PDF Page 356

```
This Time
• Dependences and hazards
• Basic pipelining scheduling
• Loop unrolling
```

## PDF Page 357

```
 Pipeline CPI
Pipeline CPI = Ideal pipeline CPI + Structural Stalls + Data Hazard Stalls + Control Stalls
 • Ideal pipeline CPI
      – Best-case performance of the implementation
 • Structural hazards
      – HW cannot support this combination of instructions
 • Data hazards
      – Instruction consumes a result not yet produced
 • Control hazards
      – Branch resolution takes time
```

## PDF Page 358

```
ILP within Basic Blocks
• The potential for overlap of different instructions
  is called instruction-level parallelism
  – Pipelining is one way to exploit ILP
• There are two major approaches to discover and
  exploit ILP:
  – Hardware-based at run-time ⇒ dynamic
  – Software-based at compile time ⇒ static
```

## PDF Page 359

```
ILP within Basic Blocks
• Software is a graph:
  – Its vertices are basic blocks, which are connected by
  – Edges, representing all possible branch decisions
• A basic block (BB) is a straight-line code sequence
  – No branches in except to the entry, and
  – No branches out except at the exit
```

## PDF Page 360

```
ILP within Basic Blocks
• Basic block ILP is generally quite small
• Average branch frequency is 15% to 25%
  – I.e., 4 to 7 instructions execute between a pair of
    branch instructions
• Instructions in a BB likely depend on each other
• The key to performance: exploiting ILP across
  multiple basic blocks
```

## PDF Page 361

```
Safely Maximizing ILP
• Program order
  – Order instructions would execute in, if
     • Executed sequentially, and
     • One at a time, as
     • Determined by original source program

           Do we need to preserve program order?
```

## PDF Page 362

```
Safely Maximizing ILP
• HW/SW goal
  – Preserve program order, but
  – Only where it affects the result of the program, and
  – Exploit parallelism!

                 When does order matter?
```

## PDF Page 363

```
 ILP Techniques
                        Technique                                               Reduces
Forwarding                                                        Data hazard stalls
Delayed branches and simple branch scheduling                     Control hazard stalls
Dynamic scheduling                                                Data hazard stalls
Branch prediction                                                 Control hazard stalls
Issuing multiple instructions per cycle                           Ideal CPI
Speculation                                                       Data and control stalls
Dynamic memory disambiguation                                     Data hazard stalls involving memory
Loop unrolling                                                    Control hazard stalls
Basic compiler pipeline scheduling                                Data hazard stalls
Compiler dependence analysis and software pipelining              Ideal CPI and data hazard stalls
```

## PDF Page 364

```
Loop-level Parallelism (LLP)
• There is often parallelism across loop iterations
     for (i=1; i<=1000; i=i+1)
        x[i] = x[i] + y[i];
• How can we exploit this parallelism?
```

## PDF Page 365

```
Loop-level Parallelism (LLP)
• Vector execution is one way: LLP ⇒ DLP
  – GPUs, DSPs, media extensions, traditional
    supercomputing (e.g., Cray)
  – Execute the same instructions on multiple data
    simultaneously
• If not vector, then: LLP ⇒ ILP
  – Dynamic exploitation via branch prediction, or
  – Static exploitation via loop unrolling
```

## PDF Page 366

```
Parallel and Dependent Instructions
• Instructions are parallel if they can execute
  simultaneously, regardless of pipeline depth
• Dependent instructions
  – Are not parallel
  – Must be executed in order
  – But may still be partially overlapped (e.g., pipelined)
```

## PDF Page 367

```
Parallel and Dependent Instructions
• There are three types of dependence
  – Data dependence (true dependence)
  – Name dependence
  – Control dependence
```

## PDF Page 368

```
Dependence and Hazards
• Dependences are a property of programs
• Dependency ⇒ potential for a hazard
  – Actual hazard, and length of stall, are properties of
    pipeline organization
```

## PDF Page 369

```
Dependence and Hazards
• Data (true) dependences
  – Indicate the possibility of a hazard
  – Determine the order results must be calculating
  – Set an upper bound on available parallelism
```

## PDF Page 370

```
Data Dependence
• Instr J is data dependent on instr I if:
   – J tries to read an operand that an earlier I writes
     I: lw x2, 20(x1)
     J: and x4, x2, x5
   – J is data dependent on instr K which is dependent on I
• What type of hazard may result?
   – Read after write (RAW) hazards
```

## PDF Page 371

```
Data Dependence
• What are the data dependences here?

Loop: fld      f0,0(x1)   // f0=array element
      fadd.d   f4,f0,f2   // add scalar in f2
      fsd      f4,0(x1)   // store result
      addi     x1,x1,−8   // decrement pointer 8B
      bne      x1,x2,Loop // branch x1≠x2
```

## PDF Page 372

```
Name Dependence #1: Anti-dependence
• Name dependence
  – Two instructions use same register, or memory
    location (name)
  – No actual flow of data between the instructions
• Anti-dependence occurs when J writes an
  operand that I reads
     I: and x4, x2, x5
     J: lw x2, 20(x1)
```

## PDF Page 373

```
Name Dependence #1: Anti-dependence
• What type of hazard may result?
  – Write after read (WAR) hazards
```

## PDF Page 374

```
Name Dependence #2: Output Dependence
• Output dependence occurs when J and I write the
  same register
   I: lw     x2, 20(x1)
   J: and x2, x4, x5
• What type of hazard may result?
  – Write after write (WAW) hazards
```

## PDF Page 375

```
Addressing Name Dependences
• How can we address name dependences?
  – Change the name, remove the dependence!
• Register renaming for register dependences
  – x86-64 has 16 general-purpose registers, but
  – Zen5 cores have 240 physical registers
• Detecting name dependences is harder for
  memory addresses
```

## PDF Page 376

```
Control Dependence
• Every instruction is control dependent on some set of
  branches
   – Except for those in the very first basic block!
• Control dependencies must be preserved to preserve
  program order
       if p1 {
          S1;          S1 is control dependent on p1
       }               S2 is control dependent on p2 but not on p1
       if p2 {
          S2;
       }
```

## PDF Page 377

```
Ignoring Control Dependence
• Control dependences need not be preserved
  – just program correctness
• E.g., we can execute instructions
  – that should not be executed, or
  – in orders that differ from program order, and
  – that violate control dependencies
• provided that we preserve
  – Data flow, and exception order
```

## PDF Page 378

```
Preserving Exception Behavior
• Changes in instruction execution order must not
  change the order in which exception are raised
• Example:
       add x2, x3, x4
       beq x2, x0, L
       ld x1, 0(x2)
  L:
• Can we move ld before beq?
```

## PDF Page 379

```
Preserving Exception Behavior
• ld and beq have no data dependence, only
  control dependence
• But, there’s a possibility of memory protection
  exception in ld
  – Just ignore it if the branch is taken!
  – This is made possible by speculation
```

## PDF Page 380

```
Preserving Data Flow
• Data flow
  – The movement of values between instructions that
    produce results and those that consume them
• Data flow is determined by both control and data
  dependences
  – Branches make data flow dynamic,
  – changing the data dependence chain
```

## PDF Page 381

```
Preserving Data Flow
• Example:
     add x1, x2, x3
     beq x4, x0, L
     sub x1, x5, x6
  L: …
     or x7, x1, x8
• Does or depend on add or sub? Both!
  – Preserving data flow means preserving both data and
    control dependence!
```

## PDF Page 382

```
Safely Violating Control Dependences
• Sometimes, control dependences can be violated without
  affecting data flow
• Example:
     add     x1, x2, x3
     beq     x12, x0, L
     sub     x4, x5, x6
     add     x5, x4, x9
  L: or      x7, x8, x9
• If x4 is unused after L, we can move sub to before beq
   – This can be determined by a compiler with liveness analysis
```

## PDF Page 383

```
Basic Pipeline Scheduling
• Assume the classic 5-stage integer pipeline
  – Integer ALU latency is 0 CC, load latency is 1 CC
  – Branches resolved in ID, delay is 1 CC
• Fully pipelined execution (functional) units
• No structural hazards (two instructions can go
  through MEM/WB if only one uses it)
            Producer           Consumer               Latency (CCs)
            FP ALU op       Another FP ALU op              3
            FP ALU op         Store double                 2
           Load double         FP ALU op                   1
           Load double        Store double                 0
```

## PDF Page 384

```
Loop Example
     for (i=999; i>=0; i=i–1)
       x[i] = x[i] + s;
• Assume:
  – f2 contains the scalar s
  – x1 contains contains the address of the
    first element, x[999]
  – x2 is precomputed so that 8(x2) is the address of
    the last element, x[0]
```

## PDF Page 385

```
Loop Example
        for (i=999; i>=0; i--)
          x[i] = x[i] + s;

L:      fld    f0, 0(x1)                            // f0=x[i]
        fadd.d f4, f0, f2                           // f4=x[i]+s
        fsd    f4, 0(x1)                            // store result
        addi x1, x1, −8                             // i--
        bne    x1, x2, L                            // branch x1≠x2
     What dependences are there from one iteration to the next?
```

## PDF Page 386

```
Unscheduled Loop Performance
                1   2   3      4     5     6        7   8   9   10 11 12 13
      fld
                F D X M W
    f0, 0(x1)
     fadd.d
    f4,f0,f2
      fsd
    f4,0(x1)
      addi
    x1,x1,-8
      bne
    x1,x2,L
```

## PDF Page 387

```
Unscheduled Loop Performance
                1   2   3      4     5     6        7   8   9   10 11 12 13
      fld
                F D X M W
    f0, 0(x1)
     fadd.d
                    F D D A1 A2 A3 A4 M W
    f4,f0,f2
      fsd
    f4,0(x1)
      addi
    x1,x1,-8
      bne
    x1,x2,L
```

## PDF Page 388

```
Unscheduled Loop Performance
                1   2   3      4     5     6        7   8   9   10 11 12 13
      fld
                F D X M W
    f0, 0(x1)
     fadd.d
                    F D D A1 A2 A3 A4 M W
    f4,f0,f2
      fsd
    f4,0(x1)
                        F F D D D X M W
      addi
    x1,x1,-8
      bne
    x1,x2,L
```

## PDF Page 389

```
Unscheduled Loop Performance
                1   2   3      4     5     6        7   8   9   10 11 12 13
      fld
                F D X M W
    f0, 0(x1)
     fadd.d
                    F D D A1 A2 A3 A4 M W
    f4,f0,f2
      fsd
    f4,0(x1)
                        F F D D D X M W
      addi
    x1,x1,-8
                                     F F F D X M W
      bne
    x1,x2,L
```

## PDF Page 390

```
Unscheduled Loop Performance
                1   2   3      4     5     6        7   8   9   10 11 12 13
      fld
                F D X M W
    f0, 0(x1)
     fadd.d
                    F D D A1 A2 A3 A4 M W
    f4,f0,f2
      fsd
    f4,0(x1)
                        F F D D D X M W
      addi
    x1,x1,-8
                                     F F F D X M W
      bne
    x1,x2,L
                                                        F D D X M W
```

## PDF Page 391

```
Unscheduled Loop Performance
L:    fld    f0, 0(x1)    // f0=x[i]
      stall, load interlock
      fadd.d f4, f0, f2   // f4=x[i]+s
      stall, data hazard
      stall, data hazard
      fsd    f4, 0(x1)    // store result
      addi x1, x1, −8     // i—
      stall, data hazard
      bne    x1, x2, L    // branch x1≠x2
      stall, branch interlock
     Latency: 5 + 1 + 2 + 1 + 1 = 10 cycles per iteration
```

## PDF Page 392

```
Rescheduling reduces stalls
     for (i=999; i>=0; i--)
       x[i] = x[i] + s;

L:   fld    f0, 0(x1)                    // f0=x[i]
     addi x1, x1, −8                     // i--
     fadd.d f4, f0, f2                   // f4=x[i]+s
     fsd    f4, 8(x1)                    // store result
     bne    x1, x2, L                    // branch x1≠x2
```

## PDF Page 393

```
Rescheduled Loop Performance
                1   2   3      4     5     6        7   8   9   10 11 12 13
      fld
                F D X M W
    f0, 0(x1)
      addi
                    F D X M W
    x1,x1,-8
     fadd.d
    f4,f0,f2
      fsd
    f4,8(x1)
      bne
     x1,x2,L
```

## PDF Page 394

```
Rescheduled Loop Performance
                1   2   3      4     5     6        7   8   9   10 11 12 13
      fld
                F D X M W
    f0, 0(x1)
      addi
                    F D X M W
    x1,x1,-8
     fadd.d
    f4,f0,f2
                        F D A1 A2 A3 A4 M W
      fsd
    f4,8(x1)
      bne
     x1,x2,L
```

## PDF Page 395

```
Rescheduled Loop Performance
                1   2   3      4     5     6        7   8   9   10 11 12 13
      fld
                F D X M W
    f0, 0(x1)
      addi
                    F D X M W
    x1,x1,-8
     fadd.d
    f4,f0,f2
                        F D A1 A2 A3 A4 M W
      fsd
    f4,8(x1)
                               F D D D X M W
      bne
     x1,x2,L
                                     F F F D X M W
```

## PDF Page 396

```
Rescheduled Loop Performance
L:   fld    f0, 0(x1)
     addi x1, x1, −8
     fadd.d f4, f0, f2
     stall, data hazard
     stall, data hazard
     fsd    f4, 8(x1)
     bne    x1, x2, L
     stall, branch interlock
      Latency: 5 + 2 + 1 = 8 cycles per iteration
```

## PDF Page 397

```
Rescheduling helped; we can do better!
• Unrolling the loop reduces overhead, exposes
  additional independent instructions to move
L:   fld    f0, 0(x1)                       // f0=x[i]
     addi   x1, x1, −8                      // i--
     fadd.d f4, f0, f2                      // f4=x[i]+s
     fsd    f4, 8(x1)                       // store result
     bne    x1, x2, L                       // branch x1≠x2
• What instructions above are overhead?
```

## PDF Page 398

```
Loop Unrolling (Finally)
• Unroll the loop
  – Replicate loop body
  – Adjust loop control and termination code
  – Adjust memory accesses dependent on loop variable
• Eliminating the branch between some iterations
  – Reduces control dependences
  – Makes wider rescheduling possible, reducing stalls
  – Increases the ratio of useful work to overhead
  – Requires more registers than before
```

## PDF Page 399

```
First: Compilers, roll out
L: fld      f0, 0(x1)
   fadd.d   f4, f0, f2
   fsd      f4, 0(x1)   // drop addi and bne
   fld      f0, -8(x1)
   fadd.d   f4, f0, f2
   fsd      f4, -8(x1) // drop addi and bne
   fld      f0, -16(x1)
   fadd.d   f4, f0, f2
   fsd      f4, -16(x1) // drop addi and bne
   fld      f0, -24(x1)
   fadd.d   f4, f0, f2
   fsd      f4, -24(x1)
   addi     x1, x1, -32 // -8*4 = 32
   bne      x1, x2, L
```

## PDF Page 400

```
Second: Identify name dependences
L: fld      f0, 0(x1)   // first iteration
   fadd.d   f4, f0, f2
   fsd      f4, 0(x1)
   fld      f0, -8(x1) // second iteration
   fadd.d   f4, f0, f2
   fsd      f4, -8(x1)
   fld      f0, -16(x1) // third iteration
   fadd.d   f4, f0, f2
   fsd      f4, -16(x1)
   fld      f0, -24(x1) // fourth iteration
   fadd.d   f4, f0, f2
   fsd      f4, -24(x1)
   addi     x1, x1, -32
   bne      x1, x2, L
```

## PDF Page 401

```
Third: Rename registers
L: fld      f0, 0(x1)
   fadd.d   f4, f0, f2
   fsd      f4, 0(x1)
   fld      f6, -8(x1)         // f0 renamed f6
   fadd.d   f8, f6, f2         // f4 renamed f8
   fsd      f8, -8(x1)
   fld      f10, -16(x1)       // f0 renamed f10
   fadd.d   f12, f10, f2       // f4 renamed f12
   fsd      f12, -16(x1)
   fld      f14, -24(x1)       // f0 renamed f14
   fadd.d   f16, f14, f2       // f4 renamed f16
   fsd      f16, -24(x1)
   addi     x1, x1, -32
   bne      x1, x2, L
```

## PDF Page 402

```
Unrolled, unscheduled performance
L: fld        f0, 0(x1)
   fadd.d     f4, f0, f2     // 1 stall (load interlock)
   fsd        f4, 0(x1)      // 2 stalls (data hazard)
   fld        f6, -8(x1)
   fadd.d     f8, f6, f2     // 1 stall (load interlock)
   fsd        f8, -8(x1)     // 2 stalls (data hazard)
   fld        f10, -16(x1)
   fadd.d     f12, f10, f2   // 1 stall (load interlock)
   fsd        f12, -16(x1)   // 2 stalls (data hazard)
   fld        f14, -24(x1)
   fadd.d     f16, f14, f2   // 1 stall (load interlock)
   fsd        f16, -24(x1)   // 2 stalls (data hazard)
   addi       x1, x1, -32
   bne        x1, x2, L   // 2 stalls (data, branch)
    Latency: 14 + 4 * (1 + 2) + 1 = 30, or 7.5 cycles per iteration
```

## PDF Page 403

```
Unrolled, rescheduled performance
L: fld      f0, 0(x1)
   fld      f6, -8(x1)
   fld      f10, -16(x1)
   fld      f14, -24(x1)
   fadd.d   f4, f0, f2
   fadd.d   f8, f6, f2
   fadd.d   f12, f10, f2
   fadd.d   f16, f14, f2
   fsd      f4, 0(x1)
   fsd      f8, -8(x1)
   fsd      f12, -16(x1)
   addi     x1, x1, -32
   fsd      f16, 8(x1)
   bne      x1, x2, L   // 1 stall (branch interlock)
        Latency: 14 + 1 = 15, or 3.75 cycles per iteration!
```

## PDF Page 404

```
Loop Unrolling Isn’t Free
• Benefits decrease with additional unrolling
• Code length increases with additional unrolling
  – This is an issue for embedded processors
  – This can increase instruction cache miss rates

                                            ECSE 425   50
```

## PDF Page 405

```
Loop Unrolling Isn’t Free
• Uses lots of registers
  – Renaming requires many registers
  – When registers become scarce: “register pressure”
  – Aggressive unrolling and scheduling can cause a
    compiler to run out of registers to use for renaming
  – Then registers must be “spilled” onto the stack!

                                           ECSE 425        51
```

## PDF Page 406

```
Compiler Perspectives: Unrolling Loops
• Suppose a loop executes n iterations
  – We want k copies of the loop
  – But n is not divisible by k
• Generate a pair of consecutive loops
  – First executes the original loop (n mod k) times
  – Second executes the unrolled loop body
  – For large n, most iterations occur in unrolled loop

                                            ECSE 425      52
```

## PDF Page 407

```
Compiler Perspectives: Dependences
• Compilers must preserve data dependences
  – Determine if loop iterations are independent
  – Rename registers during unrolling
  – Eliminate extra test and branch instructions
  – Adjust loop control and termination accordingly
  – Determine if loads and stores can be interchanged
  – Schedule the code, preserving dependences

                                          ECSE 425      53
```

## PDF Page 408

```
Compiler Perspectives: Renaming
• Dependent instructions can’t execute in parallel
• Dependence is easy to determine for registers
  since they have fixed names
• It’s much harder for memory
  – This is the “memory disambiguation” problem
  – Does 100(x4) = 20(x6)?
  – In different loop iterations, does 20(x6) = 20(x6)?

                                             ECSE 425     54
```

## PDF Page 409

```
Compiler Perspectives: Renaming
• In our example, compiler must determine that:
   0(x1) ¹ -8(x1) ¹ -16(x1) ¹ -24(x1)
• In this case, loads and stores can be interchanged

                                       ECSE 425    55
```

## PDF Page 410

```
Next Time
• Dynamic branch prediction
```


# Lecture 9
_PDF pages 411–447._

## PDF Page 411

```
                              ECSE 425 Lecture 9
                           Dynamic Branch Prediction
                                 H&P Chapter 3
he Signature,
 Arms, or Shield
cations
 tant that the full
y signature (the shield
 ordmark) appear on
                                   © Brett H. Meyer
cover of brochures, fly-
s, newsletters, and
```

## PDF Page 412

```
This Time
• Dynamic branch prediction
```

## PDF Page 413

```
 Why do we predict branch outcomes?
 • Problem: control hazards
     – Even with branch resolution in ID, the pipeline stalls
 • Solution: make an informed guess
     – Guess right? Reduce (or eliminate) the delay
     – Guess wrong? The penalty is no* worse than before

*Not strictly true but is true enough when we don’t guess wrong often!
```

## PDF Page 414

```
Recall: Static branch prediction
• Predict not-taken
  – Misprediction rate = taken branch frequency
  – Predict correctly? No penalty
  – Predict incorrectly? Penalty = branch resolution time
• Predict taken
  – Misprediction rate = untaken branch frequency
  – Predict correctly? Penalty = target calculation time
  – Predict incorrectly? Penalty = branch resolution time
```

## PDF Page 415

```
Recall: Static branch prediction
• Profiling-informed and direction-based
  – Predict forward branches (e.g., if-else) as not taken
  – Organize if-else order based on average behavior
  – Predict backward branches (e.g., loops) as taken
```

## PDF Page 416

```
Why predict branches dynamically?
• Branch delays are an obstacle to performance
  – Branches represent ~20% of instructions
  – Deeper pipelines ⇒ longer branch delays!
```

## PDF Page 417

```
Why predict branches dynamically?
• Branch prediction performance depends on
  branch prediction accuracy
• Static prediction is inaccurate, even with profiling
  – Changes in input data can change control flow
  – Branch behavior is correlated
```

## PDF Page 418

```
Why predict branches dynamically?
• Technology trends
  – When life gives you transistors,
    make history-based branch predictors!
```

## PDF Page 419

```
Dynamic Branch Prediction
• Idea: predict the outcome of a branch based on
  its past behaviour
  – Save past behavior in a memory indexed with the
    address of the branch instruction
                    Branch address

                                         <m> LSBs

                                                                  2m predictors

                                                    Small memory (branch prediction buffer)
```

## PDF Page 420

```
Dynamic Branch Prediction
                        B-#C#.5?D                             C.5?D
                                       6.5?CN+?TFA#F-D

                  ;TT+?**C-YCD?4#CFD*#+,A#F-D       U--5C,NCL.*#C#.+9?#C.TT+?**C
                                                    -+C+?A-:N,#?CF#

                                                 !?#A%CD?(CFD*#+,A#F-DC.*C?.+LMC.*CN-**F2L?P
                                                 N-**F2LMC.#C#%?CD?4#CAL-A5CAMAL?

                         =+-A??TC(F#%C2+.DA%C?4?A,#F-D

   @NT.#?CN+?TFA#F-D           B-                  a?*
                                    =+?TFA#F-D              ?-CD-#%FD9
   A.DA?LC(+-D9CFD*#+,A#F-D*         A-++?A#>

            Performance = ƒ(accuracy, cost of misprediction)
```

## PDF Page 421

```
Branch Prediction Schemes
1. 1-bit Branch Predictor
2. 2-bit Branch Predictor
3. Correlating Branch Predictor
4. Tournament Branch Predictor
```

## PDF Page 422

```
1-bit Predictors
• Branch History Table (BHT)
  – Indexed by LSBs of the address of the branch
  – Table contains 1-bit values: branch last taken or not?
  – No full address check (saves HW; causes aliasing)
  – Works for numerical code with many loops
• In a loop, a 1-bit BHT is likely wrong twice
  – Last iteration: predicts the loop continues
  – First iteration: predicts exit instead of looping
```

## PDF Page 423

```
1-bit Predictor Example
• Loop with 10 iterations
  Iteration #:              1 2 3 4 5 6 7 8 9 10
  Actual branch outcome:    T T T T T T T T T N
  Predicted branch outcome: N T T T T T T T T T

• The 1-bit predictor mispredicts twice
  – Assuming that when the branch first executed we
    predicted that it is not taken
      • This behavior is guaranteed in nested loops
  – 80% prediction accuracy
```

## PDF Page 424

```
Updating 1-bit Predictors
        Iteration Predictor Predicted Actual Update
                  Bit       Outcome Outcome
        1           N             N             T   T
        2           T             T             T   T
        3           T             T             T   T
        4           T             T             T   T
        5           T             T             T   T
        6           T             T             T   T
        7           T             T             T   T
        8           T             T             T   T
        9           T             T             T   T
        10          T             T             N   N
```

## PDF Page 425

```
1-bit Predictors Have Problems
• Problem: 1-bit prediction is wrong whenever
  there is a transition in the branching pattern
• Assume: predictor bit = T
• Actual branch sequence: NTNTNT
• How many correct predictions?
```

## PDF Page 426

```
1-bit Predictors Have Problems
• When branches alternate taken vs not,
  – A 1-bit predictor is never correct! (0%)
  – Tossing a coin (no prediction at all) gives 50%!
• However, real code has bias
  – Branches taken several times are likely taken again
• Solution: store more history
  – Try two bits!
```

## PDF Page 427

```
2-bit Predictors
• Mispredict twice in a row to change prediction
   – Count the number of ‘taken’ (not taken) outcomes
• Branch taken (not taken) twice in a row?
   – Predict “taken” (not taken)
• Branch not taken (taken) once?
   – Continue to predict “taken” (not taken)
• n prediction bits
   – 2n-1 mispredictions before prediction changes
```

## PDF Page 428

```
    scheme,apredictionmustmisstwicebeforeitischanged.FigureC.15showsthe

2-bit Predictors
    ﬁnite-stateprocessorfora2-bitpredictionscheme.

                Taken                                                                       © Elsevier 2025

                                        Not taken
             Predict taken                                       Predict taken
                  11                                                  10

                                          Taken

        Taken                                              Not taken

                                        Not taken
           Predict not taken                                   Predict not taken
                  01                                                  00

                                          Taken

                                                                   Not taken
```

## PDF Page 429

```
2-bit Predictor Example
• Consider a for loop executed again and again
  Actual outcome:       …TTTTNTTTTNTTTTNTTTTN…
  Predicted with 1-bit: …NTTTTNTTTTNTTTTNTTTT…
  Predicted with 2-bit: …TTTTTTTTTTTTTTTTTTTT…
• 1-bit predictor: 60%         Iteration     Predictor   Predicted      Actual Update
                                                Bits     Outcome       Outcome
• 2-bit predictor: 80%         1                 10         T                T              11
                               2                 11         T                T              11
                               3                 11         T                T              11
                               4                 11         T                T              11
                               5                 11         T               N               10
```

## PDF Page 430

```
Accuracy of 2-bit Predictors
• 99-100% on heavy matrix code
• 90-95% on floating point code
• 80-90% on integer code (e.g. gcc)

• What if we just add more?
  – n-bit predictor? n > 2 provides little benefit
  – 2m entries? m > 12 provides little benefit
```

## PDF Page 431

```
                                                                                          curacyrangingfromover99%to82%,oramispredictionrateof1%e18%.A4K

               Profile-based vs. 2-bit Prediction
                                                                                          entrybuffer,likethatusedfortheseresults,isconsideredsmallin2017,and
                                                                                          largerbuffercouldproducesomewhatbetterresults.
     C.2 TheMajorHurdleofPipeliningdPipelineHazards ■ C-23
                                                                                                                                                                          © Elsevier 2025
                        25%                                                                                          nasa7           1%
                                    22%
                                                                                                                  matrix300          0%
                        20%               18%
                                                                                                                   tomcatv           1%

   Misprediction rate
                                                                                    15%

                                                                                              SPEC89 benchmarks
                        15%                                                                                          doduc                        5%
                              12%                     12%
                                                11%                                                                   spice                                 9%
                        10%                                                9% 10%
                                                                                                                     fpppp                                  9%
                                                                 5% 6%
                        5%                                                                                             gcc                                          12%

                                                                                                                  espresso                        5%
                        0%
                              s     t
                                   ot   so      c     li         c   h y are                                        eqntott                                                           18%
                              es   nt   es   gc              du       d ro  2d
                          pr   eq                           do         m dl jd
                                    pr
                                                                                                                          li
                                                                               p
                         m
                        co         es                                  su 2c or                                                                               10%
                                        Integer                      Floating-point
                                                                                                                               0%     2%   4%     6% 8% 10% 12% 14% 16% 18%
                                                       Benchmark                                                                                  Frequency of mispredictions
                  Profile-based predictor performance
C.14MispredictionrateonSPEC92foraproﬁle-basedpredictorvaries                                                              2-bit predictor performance
                                                               FigureC.16Predictionaccuracyofa4096-entry2-bitpredictionbufferforth
butisgenerallybetterfortheﬂoating-pointprograms,whichhavean
                                                               SPEC89 benchmarks. The misprediction rate for the integer benchmarks (gcc
                                                           © 2026 Brett H. Meyer
mispredictionrateof9%withastandarddeviationof4%,thanforthe                               ECSE 425, W-26, Lecture 9       21
```

## PDF Page 432

```
Correlated Branches
• Why is the performance of integer code so low?
• So far, we have tried to predict the behavior of branches
  in isolation
   – We assume that the behavior of one branch is independent of
     that of another
• However, branches are often related!
```

## PDF Page 433

```
Correlated Branches
if (a==2)
      a = 0;
if (b==2)
      b = 0;
if (a!=b)
      …
• If the conditions of 1st and 2nd ifs are satisfied, the
  condition of 3rd if will not be!
• Other branches in the code carry information about
  branch of interest
• “Local” predictors can’t capture this behavior
```

## PDF Page 434

```
Correlating Branch Predictors
• Will this branch be taken or not?
  – That depends on the (local) history of this branch
  – It also depends on the (global) behavior of other
    recently taken branches!
```

## PDF Page 435

```
Correlating Branch Predictors
• Simple predictor
  – For each branch, maintain history of previous branch
  – 1-bit of predictor for each possibility
     • If the last branch was taken, take or don’t take?
     • If the last branch was not taken, take or don’t take?
```

## PDF Page 436

```
Example without Correlation
           Simple Example                         Performance of 1-bit Predictor
if (d == 0)   // B1
    d = 1                                                     Branch   Pred     Outcome Update
if (d == 1)   // B2                                     d=2    B1       N
    d = 2                                                      B2       N
    …                                                   d=0    B1
                                                               B2
B1: bne       x1,x0,B1 // d in x1                       d=2    B1
    addi      x1,x0,#1                                         B2
B2: bne       x1,x0,L                                   d=0    B1
    addi      x1,x0,#2                                         B2
L: …
```

## PDF Page 437

```
Example without Correlation
           Simple Example                         Performance of 1-bit Predictor
if (d == 0)   // B1
    d = 1                                                     Branch   Pred     Outcome Update
if (d == 1)   // B2                                     d=2    B1       N           T           T
    d = 2                                                      B2       N           T           T
    …                                                   d=0    B1       T           N          N
                                                               B2       T           N          N
B1: bne       x1,x0,B1 // d in x1                       d=2    B1       N           T           T
    addi      x1,x0,#1                                         B2       N           T           T
B2: bne       x1,x0,L                                   d=0    B1       T           N          N
    addi      x1,x0,#2                                         B2       T           N          N
L: …
```

## PDF Page 438

```
Simple Correlating Predictor
if (d == 0)
     d = 1
                   // B1
                                                                         Correlating Predictor
if (d == 1)        // B2
     d = 2                                                                 Branch   Pred   Outcome Update
     …                                                               d=2    B1      N/N        T         T/N
                                                                            B2      N/N        T         N/T
B1: bne            x1,x0,B1 // d in x1
    addi           x1,x0,#1                                          d=0    B1
B2: bne            x1,x0,L                                                  B2
    addi           x1,x0,#2                                          d=2    B1
L: …                                                                        B2
                                                                     d=0    B1
X/Y:
                                                                            B2
X: Predictor used if previous global branch not taken
Y: Predictor used if previous other branch taken

Underscore: the predictor we use
```

## PDF Page 439

```
Simple Correlating Predictor
if (d == 0)
     d = 1
                   // B1
                                                                         Correlating Predictor
if (d == 1)        // B2
     d = 2                                                                 Branch   Pred      Outcome Update
     …                                                               d=2    B1      N/N           T         T/N
                                                                            B2      N/N           T         N/T
B1: bne            x1,x0,B1 // d in x1
    addi           x1,x0,#1                                          d=0    B1      T/N           N         T/N
B2: bne            x1,x0,L                                                  B2      N/T           N         N/T
    addi           x1,x0,#2                                          d=2    B1      T/N           T         T/N
L: …                                                                        B2      N/T           T         N/T
                                                                     d=0    B1      T/N           N         T/N
X/Y:
                                                                            B2      N/T           N         N/T
X: Predictor used if previous global branch not taken
Y: Predictor used if previous global branch taken

Underscore: the predictor we use
```

## PDF Page 440

```
General Correlating Predictors
• An (m, n) predictor uses
   – m bits tracking previous global branch outcomes, and
   – n bits tracking local branch outcomes
• E.g.,
   – (0, 1): a 1-bit local branch history predictor
   – (0, 2): a 2-bit local branch history predictor
   – (1, 1): a simple correlating branch predictor
```

## PDF Page 441

```
Predictors and Predictor State
• How do (0, 2) and (2, 2) predictors compare?
• Assume 8K bits available to make 4K 2-bit
  predictors
  – A (0, 2) predictor indexes using 12 bits of PC
  – A (2, 2) predictor indexes using
     • 10 bits of PC, and
     • 2 bits of global branch history
```

## PDF Page 442

```
Correlating Predictor Performance                                                         3.4 ReducingBranchCostswithAdvancedBranchP

• Correlating predictors deliver
                                                                                                    1%                      4096 entries:
                                                                                       nASA7        0%                      2 bits per entry
                                                                                                    1%
                                                                                                                            Unlimited entries:
                                                                                                    0%
                                                                                                    0%                      2 bits per entry

  better performance
                                                                                     matrix300
                                                                                                    0%                      1024 entries:
                                                                                                    1%                      (2,2)
                                                                                      tomcatv       0%
                                                                                                    1%                   © Elsevier 2025

  – For fixed cost (e.g., 8K bits)
                                                                                                             5%
                                                                                        doduc                5%
                                                                                                             5%

                                                                 SPEC89 benchmarks
                                                                                                                    9%
                                                                                         spice                      9%

• Uncorrelating predictors
                                                                                                             5%
                                                                                                                    9%
                                                                                        fpppp                       9%
                                                                                                             5%

  scale poorly
                                                                                                                           12%
                                                                                          gcc                            11%
                                                                                                                         11%
                                                                                                             5%
                                 Integer                                             espresso                5%

  – Infinite cost
                                                                                                           4%
                                                                                                                                                 18%
                                 Benchmarks                                            eqntott
                                                                                                               6%
                                                                                                                                                 18%

    helps little!                                                                            li
                                                                                                             5%
                                                                                                                      10%
                                                                                                                      10%

                                                                                                  0% 2% 4% 6% 8% 10% 12% 14%16%18%
                                                                                                          Frequency of mispredictions

                                     Figure3.5Comparisonof2-bitpredictors.Anoncorrelatingpredictorfor4096bitsisﬁrst,
                                     correlating2-bitpredictorwithunlimitedentriesanda2-bitpredictorwith2bitsofglobalh

                                     1024entries.AlthoughthesedataareforanolderversionofSPEC,dataformorerecentSPEC
```

## PDF Page 443

```
More than one way to index a predictor
                 202 ■ ChapterThreeInstruction-LevelParallelismandItsExploitation

• We can concatenate
                                        10-bit shift register                                 © Elsevier 2025
                                                                Most recent branch
                                          Branch history                                     Branch address
                                                                result (not taken/taken)
  global history and                         10                                                        10

  branch address bits
                                                                Exclusive
  – That’s how a (2, 2)                                           OR                       1024 2-bit predictors

    predictor works!                                            10

• Or, we can do other
  things!
  – gshare XORs global
    history and address                                                                         Prediction

                 Figure3.6Agsharepredictorwith1024entries,eachbeingastandard2-bitpredictor.
```

## PDF Page 444

```
                                                             Figure3.7Atournamentpredictorusingthebranchaddresstoindexasetof2-bitselectioncounters,w

       Tournament Predictors
                                                             choosebetweenalocalandaglobalpredictor.Inthiscasetheindextotheselectortableisthecurrentbra
                                                             address.Thetwotablesarealso2-bitpredictorsthatareindexedbytheglobalhistoryandbranchadd
                                                             respectively.Theselectoractslikea2-bitpredictor,changingthepreferredpredictorforabranchaddressw
                   3.4 ReducingBranchCostswithAdvancedBranchPrediction
                                                             twomispredictsoccurin■    203
                                                                                        arow.Thenumberofbitsofthebranchaddressusedtoindextheselectortableand
                                                             localpredictortableisequaltothelengthoftheglobalbranchhistoryusedtoindextheglobalpredictiont
                                                             Notethatmispredictionisabittrickybecauseweneedtochangeboththeselector©table
                                                                                                                                                    Elsevier   2025theglob
                                                                                                                                                          andeither
                                                             localpredictor.
        Global branch history               Branch address
                                                                                                                                     8%

                 Hash                                                                                                                7%

                                                                                             Conditional branch misprediction rate
                                                                                                                                                                                                     Local 2-bit predictors
                        Global predictors         Selector                Local predictors                                           6%

                                                                                                                                     5%

                                                                                                                                     4%
                                                                                                                                                                                                     Correlating predictors
                                                                                                                                     3%
                                                                                                                                                                                                    Tournament predictors
                                                                                                                                     2%

                                                                                                                                     1%

                                                      m                                                                              0%
                                                      u      Predic
                                                                   !on                                                                   0   32 64 96 128 160 192 224 256 288 320 352 384 416 448 480 512
                                                      x                                                                                                                 Total predictor size

                                                                    Figure3.8ThemispredictionrateforthreedifferentpredictorsonSPEC89versusthesizeofthepredicto
                                                                    kilobits.Thepredictorsarealocal2-bitpredictor,acorrelatingpredictorthatisoptimallystructuredinitsus
 amentpredictorusingthebranchaddresstoindexasetof2-bitselectioncounters,which
                                                                    globalandlocalinformationateachpointinthegraph,andatournamentpredictor.Althoughthesedataarefo
localandaglobalpredictor.Inthiscasetheindextotheselectortableisthecurrentbranch
                                                                    olderversionofSPEC,dataformorerecentSPECbenchmarksshowsimilarbehavior,perhapsconvergingto
                                                                    asymptoticlimitatslightlylargerpredictorsizes.
 ablesarealso2-bitpredictorsthatareindexedbytheglobalhistoryandbranchaddress,
 lectoractslikea2-bitpredictor,changingthepreferredpredictorforabranchaddresswhen
                                                       This book belongs to Brett H Meyer (brett.meyer@mcgill.ca)                                                                                                             Copy
curinarow.Thenumberofbitsofthebranchaddressusedtoindex         © 2026theselector
                                                                                              Brett H.table
                                                                                                          Meyer   andthe                                                      ECSE 425, W-26, Lecture 9              34
```

## PDF Page 445

```
                           butnotforcorrectness.Withashorttag,therestillexistsasmallchanceforalias-

        Tagged Geometric (TAGE) Predictors
                           ing;however,thisonlyaffectspredictionaccuracy,notcorrectness.Eachofthe
                           predictorsinP(0.n)canbeastandard2-bitcounter.Inpractice,a3-bitcounter,
                           whichrequiresthreemispredictionstochangeaprediction,givesslightlybetter
                           resultsthana2-bitcounter.
                                                                                                                                                                             3.4 ReducingBranchCostswithAdvancedBranchPrediction ■
                                                                                                                                                                                                                      © Elsevier 2025
                          pc     h[0:L(1)]     pc      h[0:L(2)]     pc      h[0:L(3)]      pc        h[0:L(4)]                                           8
                                                                                                                                                                                                                       TAGE           gshare
         pc               hash        hash      hash        hash      hash        hash       hash           hash                                          7
    P(0)                P(1)                 P(2)                  P(3)                   P(4)                                                                                               6.607
                                                                                                                                                                                                              6.778
                                                                                                                                                                                                                                      6.52

                                                                                                                   Misses per one thousand instructions
                                                                                                                                                          6

       Base predictor
                        pred    tag          pred     tag          pred     tag           pred        tag                                                 5

                                                                                                                                                                                                       4.45
                                                                                                                                                          4

                           =?                    =?                    =?                        =?                                                                                  3.299
                                                                                                                                                          3
                                                                                                                                                                                                                              2.939

                                                                                                                                                          2

                                                                                                                                                                     1.301
                                                                                                                                                          1
                                                                                                                                                              0.59

                                                                                                                                                          0
                                                                             Prediction                                                                       SPECfp                  SPECint          MultiMedia               Server
gure3.9Aﬁve-componenttaggedhybridpredictorhasﬁveseparatepredictiontables,indexed            byahash
                                                                                                    Figure         ofcomparisonofthemispredictionrate(measuredasmispredictsper1000instructionsexe
                                                                                                              3.10A
ebranchaddressandasegmentofrecentbranchhistoryoflength0e4labeled“h”inthisﬁgure.            Thehash
                                                                                                    fortagged   hybridversusgshare.Bothpredictorsusethesametotalnumberofbits,althoughtaggedhybr
nbeassimpleasanexclusive-OR,asingshare.Eachpredictorisa2-bit(orpossibly3-bit)predictor.Thetagsare
                                                                                                    someofthatstoragefortags,whilegsharecontainsnotags.ThebenchmarksconsistoftracesfromSPEC
pically4e8bits.Thechosenpredictionistheonewiththelongesthistorywherethetagsalsomatch.
                                                                                                      SPECint,aseriesofmultimediaandserverbenchmarks.ThelattertwobehavemorelikeSPECint.

                                                                                                                   Moreover,multilevelandmultistagedesignsprovideawayaroundthesp
```

## PDF Page 446

```
                         zero.Thispredictionismadeusingabranch-targetbuffer(BTB)orbranch-                                                              predictedtakenbuttheBTBreturnsamiss,thentheprocessormuststopfe

        Branch Target Buffers
                         targetcache,acachethatstoresthepredictedaddressforthenextinstructionafter                                                  untilthecurrentinstructionisfetchedanddecodedinordertocalculateits
                                                                                                                                                                  address.Thetargetsoffrequentlyexecutingtakenbranchesareinsertedin
                         abranch.Figure3.12showsaBTB.Eachentryincludesapredictedtarget,aswell                                                      BTB,replacingthetargetsforbranchesthatarenotrecentlyusedorare
                         asatagwiththePCofthebranchthattheentryrefersto.BTBentriesaretaggedso                                                  frequentlynottaken.Weneedtostoreonlythepredicted-takenbranches
                         thattheprocessoravoidsusingthetargetaddressforthewrongbranchinthecase

                                                                                                                                                                                           Send PC to memory and
                                                                                                                                                                                             branch-target buffer
                                   PC of instruction to fetch

                                                 Look up                        Predicted PC                                                 IF
                                                                                                                                                                                    No          Entry found in          Yes
                                                                                                                                                                                                branch-target
                                                                                                                                                                                                   buffer?

        Number of
        entries
        in branch-                                                                                                                                                                                                       Send out
        target                                                                                                                                                                                                          predicted
                                                                                                                                                                           Is                                               PC
        buffer                                                                                                                                            No          instruction         Yes
                                                                                                                                                                        a taken
                                                                                                                                                                       branch?
                                                                                                                                              ID

                                                                                                                                                                                                             No            Taken           Yes
                                                                                                                                                     Normal                                                               branch?
                                                                                                                                                   instruction
                                                      No: instruction is not                                                                       execution

                                             =        predicted to be a taken
                                                      branch; proceed normally
                                                                                                                                                                                       Enter              Mispredicted branch,        Branch correctly
                                                                                                                                                                                branch instruction       kill fetched instruction;       predicted;
                      Yes: then instruction is taken branch and predicted                                                                   EX                                 address and next          restart fetch at other     continue execution
                      PC should be used as the next PC                                                                                                                           PC into branch-           target; delete entry        with no stalls
                                                                                                                                                                                   target buffer             from target buffer
 3.12A© Elsevier    2025
          branch-target buffer.ThePCoftheinstructionbeingfetchedismatchedagainstasetofinstruction
 sesstoredintheﬁrstcolumn;theserepresenttheaddressesofknownbranches.IfthePCmatchesoneof    Figure3.13Thestepsinvolvedinhandlinganinstructionwithabranch-targetbuffer.
entries,thentheinstructionbeingfetchedisatakenbranch,andthesecondﬁeld,predictedPC,containsthe
 ionforthenextPCafterthebranch.Fetchingbeginsimmediatelyatthataddress.Thethirdﬁeld,whichis
al,maybeusedforextrapredictionstatebits.
```

## PDF Page 447

```
Next Time
• Dynamic Scheduling!
```


# Lecture 10
_PDF pages 448–512._

## PDF Page 448

```
                           ECSE 425 Lecture 10
                           Dynamic Scheduling
                              H&P Chapter 3
he Signature,
 Arms, or Shield
cations
 tant that the full
y signature (the shield
 ordmark) appear on
                                © Brett H. Meyer
cover of brochures, fly-
s, newsletters, and
```

## PDF Page 449

```
This Time
• Dynamic Scheduling!
```

## PDF Page 450

```
Tomasulo’s Algorithm (TA)
• For IBM 360/91, circa 1966
  – Before caches!
• Goal
  – High performance without special compilers
  – Small number of FP registers (four in the 360)
  – Opportunity for compiler scheduling was limited
```

## PDF Page 451

```
Tomasulo’s Algorithm (TA)
• Key idea:
  – Dynamic hazard detection and elimination
  – Track availability of operands (respect RAW)
  – Rename registers in HW (remove WAR and WAW)
• Why study a computer from 1966?
  – Its descendants have flourished!
  – Alpha 21264, HP 8000, MIPS 10000, Pentium III, PowerPC
    604, Intel Core 2, …
  – … and, I don’t have time to redesign the examples!
```

## PDF Page 452

```
Register Renaming in TA
• WAR and WAW hazards

    DIVD F0,F2,F4               DIVD Q,F2,F4
    ADDD F6,F0,F8               ADDD R,Q,F8
    SD F6,0(R1)                 SD R,0(R1)
    SUBD F8,F10,F14             SUBD S,F10,F14
    MULD F6,F10,F8              MULD T,F10,S
```

## PDF Page 453

```
Register Renaming in TA
• Renaming using Reservation Stations (RS)
  1. Dispatch instructions to an RS
    • This renames the destination operand!
  2. Get input operands from the RF if possible
  3. Track which other RS entries produce needed results
    • This renames the source operands!
• If there are more RS than registers, then HW can
  eliminate dependences the compiler can’t!
```

## PDF Page 454

```
Standard FP Pipeline
             IF     ID                  EX           MEM            WB

                                                       Data cache
      Instruction
      queue
                         FP registers
```

![page 454 image](images/img-454-821.png)

## PDF Page 455

```
Tomasulo’s Dynamic Pipeline
                    IF

               ID/IS

                EX

 No MEM stage,
 MEM becomes a FU

                WB       © 2026 Brett H. Meyer   ECSE 425, W-26, Lecture 10   8
```

![page 455 image](images/img-455-822.png)

## PDF Page 456

```
Three Stages of TA-FP
• Issue—send
  instruction to RS
  – Free RS? (No
    structural hazard)
  – Issue instruction,
    send operands
  – This renames
    registers!
```

![page 456 image](images/img-456-823.png)

## PDF Page 457

```
Three Stages of TA-FP
• Execute—operate
  on operands
  – When all operands
    ready, execute!
  – If not ready, watch
    CDB for results
```

![page 457 image](images/img-457-824.png)

## PDF Page 458

```
Three Stages of TA-FP
• Write Result—
  update FP RF
  – Write on CDB to all
    waiting units
  – Mark reservation
    station available
```

![page 458 image](images/img-458-825.png)

## PDF Page 459

```
Load and Store Execution
• Loads and stores require two-step execution
• Load and store issue
  – Compute effective address
  – Issue to the load/store buffer
• Load and store execution
  – Load: execute as the memory unit becomes available
  – Store: have to wait for data too
```

![page 459 image](images/img-459-826.png)

## PDF Page 460

```
Operation and Data Movement
• Operation bus:
  data + destination
• CDB: data + source
  – Broadcasts 64b of
    data
  – Also, 4b of FU src
    address
```

![page 460 image](images/img-460-827.png)

## PDF Page 461

```
Operation and Data Movement
• CDB implements forwarding and bypassing
  – Results are transmitted from one FU to another
  – Adds one cycle of latency between producing and
    consuming instructions: results available in WB only
```

![page 461 image](images/img-461-828.png)

## PDF Page 462

```
Tomasulo’s Algorithm
• FP operations:
  – Go through the vertical pipeline
• Integer operations:
  – In parallel, they use the traditional 5-stage pipeline
```

## PDF Page 463

```
Tomasulo Example
• Assume functional units
  are pipelined
• # CCs to complete after     L.D             F6,34(R2)
  all operands are available: L.D             F2,45(R3)
   – LD.D: 2 CC after issue   MUL.D           F0,F2,F4
   – ADD/SUB 2                SUB.D           F8,F2,F6
   – MULT 10, DIV 40          DIV.D           F10,F0,F6
                              ADD.D           F6,F8,F2
• Writing to CDB: 1 CC after
  completion
```

## PDF Page 464

```
 Tomasulo Example
                !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
                   !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
                   LM          N2    34R   ST                                LFU-V    :F
                   LM          NT    4;R   S3                                LFU-T    :F
Instruction stream <=L>M N?           NT   N4                                LFU-3    :F
                   @=*M        NA     N2   NT
                   M!BM        NV?    N?   N2                                                            3 Load/Buffers
                   IMMM        N2     NA   NT

                S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                             <EQ/ =+Q/ >C#?     @R      AN     AO     BN      BO
          FU count                I--V  :F
                                  I--T  :F
          down                    I--3  :F                                                 3 FP Adder R.S.
                                  <CCAV :F                                                 2 FP Mult R.S.
                                  <CCAT :F

                S/CE#$/B*B/#CT$*#$+$C#I
                   aCFDE                        aE     a;      ac     aG      ae     aWE      aW;      III   agE
       Clock cycle    !                aK
       counter
```

## PDF Page 465

```
Tomasulo Example Cycle 1
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U                           LFV-U    :.#   34RST
       LM          NT    4;R   S3                                LFV-T    YF
       =>L?M N@           NT   N4                                LFV-3    YF
       A>*M        NB     N2   NT
       M!CM        NU@    N@   N2
       IMMM        N2     NB   NT

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#?     @R      AN     AO     BN      BO
                      I--U  YF
                      I--T  YF
                      I--3  YF
                      =CaAU YF
                      =CaAT YF

    S/CE#$/B*B/#CT$*#$+$C#I
      EaFDc                         aE     a;      ac     aG      ae     aWE    aW;     III   agE
           !                   aK                        LFV-U
```

## PDF Page 466

```
Tomasulo Example Cycle 2
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U                           LFV-U    :.#   34RST
       LM          NT    4;R   S3    T                           LFV-T    :.#   4;RS3
       Y=L>M N?           NT   N4                                LFV-3    @F
       A=*M        NB     N2   NT
       M!CM        NU?    N?   N2
       IMMM        N2     NB   NT

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#?     @R      AN     AO     BN      BO
                      I--U  @F
                      I--T  @F
                      I--3  @F
                      YCaAU @F
                      YCaAT @F

    S/CE#$/B*B/#CT$*#$+$C#I
      EaFDc                         aE     a;      ac     aG      ae     aWE    aW;     III   agE
           !                   aK         LFV-T          LFV-U

     Note: Can have multiple loads outstanding
```

## PDF Page 467

```
Tomasulo Example Cycle 3
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                   *C#+ I--B.##
       LM          N2    34R   ST    U      3                   LFV-U    :.#   34RST
       LM          NT    4;R   S3    T                          LFV-T    :.#   4;RS3
       Y=L>M N?           NT   N4    3                          LFV-3    @F
       A=*M        NB     N2   NT
       M!CM        NU?    N?   N2
       IMMM        N2     NB   NT

    S/#/BU+$EF"*V$+$EF"#I                  VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R         AN     AO     BN      BO
                      I--U  @F
                      I--T  @F
                      I--3  @F
                      YCaAU :.# Y=L>M             SEN4c LFV-T
                      YCaAT @F

    S/CE#$/B*B/#CT$*#$+$C#I
      daFDe                         aE    a;      ac    aG       ae     aWE    aW;     III   agE
           !                   aK   YCaAU LFV-T         LFV-U

     • Note: registers names are removed (“renamed”) in Reservation
       Stations; MULT issued
     • Load1 completing; what©is2026
                                  waiting
                                     Brett H. for Load1?
                                              Meyer        ECSE 425, W-26, Lecture 10              20
```

## PDF Page 468

```
Tomasulo Example Cycle 4
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4                   LFV-T    Y.#   4;RS3
       =>L?M N@           NT   N4    3                           LFV-3    :F
       A>*M        NB     N2   NT    4
       M!CM        NU@    N@   N2
       IMMM        N2     NB   NT

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                      I--U Y.# A>*M =aIUE             LFV-T
                      I--T  :F
                      I--3  :F
                      =CcAU Y.# =>L?M     SaN4E LFV-T
                      =CcAT :F

    S/CE#$/B*B/#CT$*#$+$C#I
      dcFDe                         aE     a;      ac     aG      ae     aWE    aW;     III   agE
           !                   aK   =CcAU LFV-T          =aIUE I--U

     • Load2 completing; what is waiting for Load2?
```

## PDF Page 469

```
Tomasulo Example Cycle 5
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3                           LFV-3    :F
       @=*M        NA     N2   NT    4
       M!BM        NU?    N?   N2    ;
       IMMM        N2     NA   NT

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                     T I--U C.# @=*M YaIUE YaITE
                       I--T  :F
                       I--3  :F
                    U? YCcAU C.# Y=L>M YaITE SaN4E
                       YCcAT C.# M!BM        YaIUE YCcAU

    S/CE#$/B*B/#CT$*#$+$C#I
      dcFDe                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
           !                   aK   YCcAU YaITE          YaIUE I--U YCcAT

     • Timer starts down for Add1, Mult1
```

## PDF Page 470

```
Tomasulo Example Cycle 6
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3                           LFV-3    :F
       @=*M        NA     N2   NT    4
       M!BM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                     U I--U C.# @=*M YaIUE YaITE
                       I--T C.# IMMMc        YaITE I--U
                       I--3  :F
                     d YCeAU C.# Y=L>M YaITE SaN4E
                       YCeAT C.# M!BM        YaIUE YCeAU

    S/CE#$/B*B/#CT$*#$+$C#I
      IeFDJ                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
           !                   aK   YCeAU YaITE          I--T    I--U YCeAT

     • Issue ADDD here despite name dependency on F6?
```

## PDF Page 471

```
Tomasulo Example
• What happens when there is
  – A Load to F6
  – Followed by an ADD that writes to F6?
• Anyone who uses the result of the Load:
  – They wait for the Load buffer (e.g. Load2)
• Anyone who uses the results of the Add:
  – Waits for the RS (e.g. RS1)
  – This includes register F6
```

## PDF Page 472

```
Tomasulo Example Cycle 7
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3                           LFV-3    :F
       @=*M        NA     N2   NT    4       B
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                     ? I--U a.# @=*M YEIUc YEITc
                       I--T a.# IMMMd        YEITc I--U
                       I--3  :F
                     A YCeAU a.# Y=L>M YEITc SEN4c
                       YCeAT a.# M!CM        YEIUc YCeAU

    S/CE#$/B*B/#CT$*#$+$C#I
      IeFDJ                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
           !                   aK   YCeAU YEITc          I--T    I--U YCeAT

     • Add1 (SUBD) completing; what is waiting for it?
```

## PDF Page 473

```
Tomasulo Example Cycle 8
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3                           LFV-3    :F
       @=*M        NA     N2   NT    4       B      A
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                     T I--T a.# IMMME cYdYe YcITe
                       I--3  :F
                     B YCIAU a.# Y=L>M YcITe ScN4e
                       YCIAT a.# M!CM        YcIUe YCIAU

    S/CE#$/B*B/#CT$*#$+$C#I
      JIFDK                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
           !                   aK   YCIAU YcITe          I--T cYdYe YCIAT
```

## PDF Page 474

```
Tomasulo Example Cycle 9
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3                           LFV-3    :F
       @=*M        NA     N2   NT    4       B      A
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                     U I--T a.# IMMME cYdYe YcITe
                       I--3  :F
                     2 YCIAU a.# Y=L>M YcITe ScN4e
                       YCIAT a.# M!CM        YcIUe YCIAU

    S/CE#$/B*B/#CT$*#$+$C#I
      JIFDK                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
           !                   aK   YCIAU YcITe          I--T cYdYe YCIAT
```

## PDF Page 475

```
Tomasulo Example Cycle 10
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3                           LFV-3    :F
       @=*M        NA     N2   NT    4       B      A
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2      U?

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                     ? I--T a.# IMMME cYdYe YcITe
                       I--3  :F
                     ; YCIAU a.# Y=L>M YcITe ScN4e
                       YCIAT a.# M!CM        YcIUe YCIAU

    S/CE#$/B*B/#CT$*#$+$C#I
      JIFDK                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
          !"                   aK   YCIAU YcITe          I--T cYdYe YCIAT

     • Add2 (ADDD) completing; what is waiting for it?
```

## PDF Page 476

```
Tomasulo Example Cycle 11
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3                           LFV-3    :F
       @=*M        NA     N2   NT    4       B      A
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2      U?     UU

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                       I--T  :F
                       I--3  :F
                     4 YCaAU E.# Y=L>M YcITd ScN4d
                       YCaAT E.# M!CM        YcIUd YCaAU

    S/CE#$/B*B/#CT$*#$+$C#I
      eaFDI                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
          !!                   aK   YCaAU YcITd         cYJYRYdcYJYd YCaAT

    • Write result of ADDD here?
    • All quick instructions complete in this cycle!
```

## PDF Page 477

```
Tomasulo Example Cycle 12
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3                           LFV-3    :F
       @=*M        NA     N2   NT    4       B      A
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2      U?     UU

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                       I--T  :F
                       I--3  :F
                     3 YCaAU E.# Y=L>M YcITd ScN4d
                       YCaAT E.# M!CM        YcIUd YCaAU

    S/CE#$/B*B/#CT$*#$+$C#I
      eaFDI                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
          !"                   aK   YCaAU YcITd         cYJYRYdcYJYd YCaAT
```

## PDF Page 478

```
Tomasulo Example Cycle 13
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3                           LFV-3    :F
       @=*M        NA     N2   NT    4       B      A
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2      U?     UU

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                       I--T  :F
                       I--3  :F
                     T YCaAU E.# Y=L>M YcITd ScN4d
                       YCaAT E.# M!CM        YcIUd YCaAU

    S/CE#$/B*B/#CT$*#$+$C#I
      eaFDI                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
          !"                   aK   YCaAU YcITd         cYJYRYdcYJYd YCaAT
```

## PDF Page 479

```
Tomasulo Example Cycle 14
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3                           LFV-3    :F
       @=*M        NA     N2   NT    4       B      A
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2      U?     UU

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                       I--T  :F
                       I--3  :F
                     U YCaAU E.# Y=L>M YcITd ScN4d
                       YCaAT E.# M!CM        YcIUd YCaAU

    S/CE#$/B*B/#CT$*#$+$C#I
      eaFDI                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
          !"                   aK   YCaAU YcITd         cYJYRYdcYJYd YCaAT
```

## PDF Page 480

```
Tomasulo Example Cycle 15
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U      3       4            LFV-U    :F
       LM          NT    4;R   S3    T      4       ;            LFV-T    :F
       Y=L>M N?           NT   N4    3      U;                   LFV-3    :F
       @=*M        NA     N2   NT    4      B       A
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2      U?     UU

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                       I--T  :F
                       I--3  :F
                     ? YCaAU E.# Y=L>M YcITd ScN4d
                       YCaAT E.# M!CM        YcIUd YCaAU

    S/CE#$/B*B/#CT$*#$+$C#I
      eaFDI                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
          !"                   aK   YCaAU YcITd         cYJYRYdcYJYd YCaAT

     • Mult1 (MULTD) completing; what is waiting for it?
```

## PDF Page 481

```
Tomasulo Example Cycle 16
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U      3      4             LFV-U    :F
       LM          NT    4;R   S3    T      4      ;             LFV-T    :F
       Y=L>M N?           NT   N4    3      U;     U2            LFV-3    :F
       @=*M        NA     N2   NT    4      B      A
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2      U?     UU

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                       I--T  :F
                       I--3  :F
                       YCaAU :F
                    4? YCaAT E.# M!CM YcN4 YdIUe

    S/CE#$/B*B/#CT$*#$+$C#I
      IaFDJ                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
          !"                   aK   YcN4 YdITe          dYKYRYedYKYe YCaAT

     • Just waiting for Mult2 (DIVD) to complete
```

## PDF Page 482

```
    Faster than light
      computation
(skip a couple of cycles)
```

## PDF Page 483

```
Tomasulo Example Cycle 55
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U      3      4             LFV-U    :F
       LM          NT    4;R   S3    T      4      ;             LFV-T    :F
       Y=L>M N?           NT   N4    3      U;     U2            LFV-3    :F
       @=*M        NA     N2   NT    4      B      A
       M!CM        NU?    N?   N2    ;
       IMMM        N2     NA   NT    2      U?     UU

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                       I--T  :F
                       I--3  :F
                       YCaAU :F
                     U YCaAT E.# M!CM YcN4 YdIUe

    S/CE#$/B*B/#CT$*#$+$C#I
      IaFDJ                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
          !!                   aK   YcN4 YdITe          dYKYRYedYKYe YCaAT
```

## PDF Page 484

```
Tomasulo Example Cycle 56
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       Y=L>M N?           NT   N4    3      U;     U2            LFV-3    :F
       @=*M        NA     N2   NT    4       B      A
       M!CM        NU?    N?   N2    ;      ;2
       IMMM        N2     NA   NT    2      U?     UU

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#? @R          AN     AO     BN      BO
                       I--U  :F
                       I--T  :F
                       I--3  :F
                       YCaAU :F
                     ? YCaAT E.# M!CM YcN4 YdIUe

    S/CE#$/B*B/#CT$*#$+$C#I
      IaFDJ                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
          !"                   aK   YcN4 YdITe          dYKYRYedYKYe YCaAT

     • Mult2 (DIVD) is completing; what is waiting for it?
```

## PDF Page 485

```
Tomasulo Example Cycle 57
    !"#$BC'$EF"*#$+$C#I                   -./' 0BE$/
       !"#ABCDA(F"         N   O    !##C/ 3FQR S/#CT$                    *C#+ I--B.##
       LM          N2    34R   ST    U       3      4            LFV-U    :F
       LM          NT    4;R   S3    T       4      ;            LFV-T    :F
       <=L>M N?           NT   N4    3      U;     U2            LFV-3    :F
       @=*M        NA     N2   NT    4       B      A
       M!CM        NU?    N?   N2    ;      ;2     ;B
       IMMM        N2     NA   NT    2      U?     UU

    S/#/BU+$EF"*V$+$EF"#I                   VW     V;     SV      SV
                 <EQ/ =+Q/ >C#?     @R      AN     AO     BN      BO
                      I--U  :F
                      I--T  :F
                      I--3  :F
                      <CaAU :F
                      <CaAT :F

    S/CE#$/B*B/#CT$*#$+$C#I
      EaFDc                         aE     a;      ac     aG      ae     aWE   aW;      III   agE
          !"                   aK   <dN4 <eITI          e<J<R<Ie<J<I S.#CaA

     • Once again: In-order issue, out-of-order execution/completion.
```

## PDF Page 486

```
Tomasulo Loop Example
•   New assumptions
     – Multiply: 4 cycles
     – 1st load: 8 cycles (L1 cache miss)
     – 2nd load: 1 cycle (L1 cache hit)
     – All stores: 1 cycle
     – Load/Store FUs are not pipelined             Loop: L.D          F0,0(R1)
     – All other FUs are pipelined                        MULT.D       F4,F0,F2
     – Branches are resolved very quickly                 S.D          F4,0(R1)
       (target inst can be issued in next CC)             SUBI         R1,R1,#8
     – Issue and fetch of all instructions
       (even int) are in order                            BNEZ         R1,Loop
•   We’ll show SUBI, BNEZ executing
•   We’ll execute two iterations
```

## PDF Page 487

```
Loop Example
             !"#ABC'AEF"*#A+AC#I*                           -./' 0BEA/
                !N-O !"#AB&DAEF"         3     Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
                  *    +I       -.        .    L*                            +FMN*    2F
 Iteration        *    34+RI    -S       -.    -T                            +FMNT    2F
 Count            *    UI       -S        .    L*                            +FMN9    2F
                  T    +I       -.        .    L*                            UAFB:*   2F
                  T    34+RI    -S       -.    -T                            UAFB:T   2F
                  T    UI       -S        .    L*                            UAFB:9   2F
             O/#/B>+AEF"*?A+AEF"#I                     ?@     ?A    O?*
                                                                                                       Added Store Buffers
                NES/   B+S/ VC#W        CT     a3      aQ     E3    EQ       RF</I
                       ;NN*  2F                                             +I         -.    .         L*
                       ;NNT  2F                                             34+RI      -S    -.        -T
                       ;NN9  2F                                             UI         -S    .         L*
                       3&<A* 2F                                             U4Z!       L*    L*        >?
                       3&<AT 2F                                             Z2@A       L*   +FFB
             O/cE#A/B*B/#C8A*#A+AC#                                                                          Instruction Loop
              !"#$%     !"              =d    =A       =e    =I     =g       =@d =@A        KKK       =id
                  #      $#    =C

                                    Value of Register used for address, iteration control
```

## PDF Page 488

```
Loop Example Cycle 1
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.    .    L*       *                    +FMN*    23#    4.
                                                                 +FMNR    SF
                                                                 +FMNT    SF
                                                                 UAFB3*   SF
                                                                 UAFB3R   SF
                                                                 UAFB3T   SF
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W      CT   a3      aQ     E3    EQ       RF</I
               9NN*  SF                                         +I         -.    .         L*
               9NNR  SF                                         :;+YI      -Z    -.        -R
               9NNT  SF                                         UI         -Z    .         L*
               :&>A* SF                                         U;?!       L*    L*        @4
               :&>AR SF                                         ?SAB       L*   +FFC
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e    =I     =g       =@d =@A        KKK       =id
          "      #$    =C +FMN*
```

## PDF Page 489

```
Loop Example Cycle 2
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *                    +FMN*    23#    4.
          *    RS+TI    -U    -.   -9       9                    +FMN9    :F
                                                                 +FMN;    :F
                                                                 YAFB3*   :F
                                                                 YAFB39   :F
                                                                 YAFB3;   :F
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT        a3      aQ     E3    EQ       RF</I
               ZNN*  :F                                         +I         -.    .         L*
               ZNN9  :F                                         RS+TI      -U    -.        -9
               ZNN;  :F                                         YI         -U    .         L*
               R&>A* 23# R&>AN            L?-9@ +FMN*           YSA!       L*    L*        B4
               R&>A9 :F                                         A:Ca       L*   +FFE
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          #      $%    =C +FMN*           R&>A*
```

## PDF Page 490

```
Loop Example Cycle 3
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *                    +FMN*    23#    4.
          *    RS+TI    -U    -.   -9       9                    +FMN9    :F
          *    ;I       -U     .   L*       Y                    +FMNY    :F
                                                                 ;AFB3*   23#    4.       R&ZA*
                                                                 ;AFB39   :F
                                                                 ;AFB3Y   :F
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT        a3      aQ     E3    EQ       RF</I
               >NN*  :F                                         +I         -.    .         L*
               >NN9  :F                                         RS+TI      -U    -.        -9
               >NNY  :F                                         ;I         -U    .         L*
               R&ZA* 23# R&ZAN            L?-9@ +FMN*           ;SA!       L*    L*        B4
               R&ZA9 :F                                         A:Ca       L*   +FFE
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          #      $%    =C +FMN*           R&ZA*

      • Implicit renaming sets up data flow graph
```

## PDF Page 491

```
Loop Example Cycle 4
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *                    +FMN*    23#    4.
          *    RS+TI    -U    -.   -9       9                    +FMN9    :F
          *    ;I       -U     .   L*       Y                    +FMNY    :F
                                                                 ;AFB3*   23#    4.       R&ZA*
                                                                 ;AFB39   :F
                                                                 ;AFB3Y   :F
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT        a3      aQ     E3    EQ       RF</I
               >NN*  :F                                         +I         -.    .         L*
               >NN9  :F                                         RS+TI      -U    -.        -9
               >NNY  :F                                         ;I         -U    .         L*
               R&ZA* 23# R&ZAN            L?-9@ +FMN*           ;SA!       L*    L*        B4
               R&ZA9 :F                                         A:Ca       L*   +FFE
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          #      $%    =C +FMN*           R&ZA*

      • Dispatching SUBI Instruction (not in FP queue)
```

## PDF Page 492

```
Loop Example Cycle 5
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *                    +FMN*    23#    4.
          *    RS+TI    -U    -.   -9       9                    +FMN9    :F
          *    ;I       -U     .   L*       Y                    +FMNY    :F
                                                                 ;AFB3*   23#    4.       R&ZA*
                                                                 ;AFB39   :F
                                                                 ;AFB3Y   :F
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT        a3      aQ     E3    EQ       RF</I
               >NN*  :F                                         +I         -.    .         L*
               >NN9  :F                                         RS+TI      -U    -.        -9
               >NNY  :F                                         ;I         -U    .         L*
               R&ZA* 23# R&ZAN            L?-9@ +FMN*           ;SA!       L*    L*        B4
               R&ZA9 :F                                         A:Ca       L*   +FFE
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          #      $%    =C +FMN*           R&ZA*

      • And, BNEZ instruction (not in FP queue)
```

## PDF Page 493

```
Loop Example Cycle 6
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *                    +FMN*    23#    4.
          *    RS+TI    -U    -.   -9       9                    +FMN9    23#    :9
          *    ;I       -U     .   L*       Y                    +FMNY    ZF
          9    +I       -.     .   L*       >                    ;AFB3*   23#    4.       R&?A*
                                                                 ;AFB39   ZF
                                                                 ;AFB3Y   ZF
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT        a3      aQ     E3    EQ       RF</I
               @NN*  ZF                                         +I         -.    .         L*
               @NN9  ZF                                         RS+TI      -U    -.        -9
               @NNY  ZF                                         ;I         -U    .         L*
               R&?A* 23# R&?AN            LA-9B +FMN*           ;SC!       L*    L*        a4
               R&?A9 ZF                                         CZEc       L*   +FFd
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          #      $%    =C +FMN9           R&?A*

      • Notice that F0 never sees Load from location 80
```

## PDF Page 494

```
Loop Example Cycle 7
           !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
              !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
                *    +I       -.     .   L*       *                    +FMN*    23#    4.
                *    RS+TI    -U    -.   -9       9                    +FMN9    23#    :9
                *    ;I       -U     .   L*       Y                    +FMNY    ZF
                9    +I       -.     .   L*       >                    ;AFB3*   23#    4.       R&?A*
                9    RS+TI    -U    -.   -9       :                    ;AFB39   ZF
                                                                       ;AFB3Y   ZF
           O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
              NES/   B+S/ VC#W CT        a3      aQ     E3    EQ       RF</I
                     @NN*  ZF                                         +I         -.    .         L*
                     @NN9  ZF                                         RS+TI      -U    -.        -9
                     @NNY  ZF                                         ;I         -U    .         L*
                     R&?A* 23# R&?AN            LA-9B +FMN*           ;SC!       L*    L*        a4
                     R&?A9 23# R&?AN            LA-9B +FMN9           CZEc       L*   +FFd
           O/cE#A/B*B/#C8A*#A+AC#
            !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
                #      #$    =C +FMN9           R&?A9

• RF completely detached from computation: first and second iteration completely overlapped
```

## PDF Page 495

```
Loop Example Cycle 8
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *                    +FMN*    23#    4.
          *    RS+TI    -U    -.   -9       9                    +FMN9    23#    :9
          *    ;I       -U     .   L*       Y                    +FMNY    ZF
          9    +I       -.     .   L*       >                    ;AFB3*   23#    4.       R&?A*
          9    RS+TI    -U    -.   -9       :                    ;AFB39   23#    :9       R&?A9
          9    ;I       -U     .   L*       4                    ;AFB3Y   ZF
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT        a3      aQ     E3    EQ       RF</I
               @NN*  ZF                                         +I         -.    .         L*
               @NN9  ZF                                         RS+TI      -U    -.        -9
               @NNY  ZF                                         ;I         -U    .         L*
               R&?A* 23# R&?AN            LA-9B +FMN*           ;SC!       L*    L*        a4
               R&?A9 23# R&?AN            LA-9B +FMN9           CZEc       L*   +FFd
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          #      $%    =C +FMN9           R&?A9
```

## PDF Page 496

```
Loop Example Cycle 9
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *      M             +FN2*    34#    R.
          *    ST+UI    -9    -.   -:       :                    +FN2:    34#    ;:
          *    YI       -9     .   L*       Z                    +FN2Z    >F
          :    +I       -.     .   L*       ?                    YAFB4*   34#    R.       S&@A*
          :    ST+UI    -9    -.   -:       ;                    YAFB4:   34#    ;:       S&@A:
          :    YI       -9     .   L*       R                    YAFB4Z   >F
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT        a3      aQ     E3    EQ       RF</I
               A22*  >F                                         +I         -.    .         L*
               A22:  >F                                         ST+UI      -9    -.        -:
               A22Z  >F                                         YI         -9    .         L*
               S&@A* 34# S&@A2            LB-:C +FN2*           YTa!       L*    L*        ER
               S&@A: 34# S&@A2            LB-:C +FN2:           a>cd       L*   +FFe
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          #      $%    =C +FN2:           S&@A:

      • Load1 completing: who is waiting? Note: Dispatching SUBI
```

## PDF Page 497

```
Loop Example Cycle 10
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *      M    *.       +FN2*    3F
          *    4R+SI    -T    -.   -U       U                    +FN2U    9:#    ;U
          *    YI       -T     .   L*       Z                    +FN2Z    3F
          U    +I       -.     .   L*       [     *.             YAFB:*   9:#    ?.       4&]A*
          U    4R+SI    -T    -.   -U       ;                    YAFB:U   9:#    ;U       4&]AU
          U    YI       -T     .   L*       ?                    YAFB:Z   3F
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT     a3         aQ     E3    EQ       RF</I
               A22*  3F                                         +I         -.    .         L*
               A22U  3F                                         4R+SI      -T    -.        -U
               A22Z  3F                                         YI         -T    .         L*
          T    4&]A* 9:# 4&]A2 4B?.C La-UE                      YRc!       L*    L*        d?
               4&]AU 9:# 4&]A2       La-UE +FN2U                c3eI       L*   +FFJ
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          "#     $%    =C +FN2U           4&]AU

      • Load2 completing: who is waiting? Note: Dispatching BNEZ
```

## PDF Page 498

```
Loop Example Cycle 11
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *      M    *.       +FN2*    3F
          *    4R+SI    -T    -.   -U       U                    +FN2U    3F
          *    9I       -T     .   L*       :                    +FN2:    ;Y#    ZT
          U    +I       -.     .   L*       Z     *.    **       9AFBY*   ;Y#    [.       4&?A*
          U    4R+SI    -T    -.   -U       ]                    9AFBYU   ;Y#    ]U       4&?AU
          U    9I       -T     .   L*       [                    9AFBY:   3F
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT     a3         aQ     E3    EQ       RF</I
               A22*  3F                                         +I         -.    .         L*
               A22U  3F                                         4R+SI      -T    -.        -U
               A22:  3F                                         9I         -T    .         L*
          :    4&?A* ;Y# 4&?A2 4B[.C La-UE                      9Rc!       L*    L*        d[
          T    4&?AU ;Y# 4&?A2 4B]UC La-UE                      c3eI       L*   +FFJ
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          ""     #$    =C +FN2:           4&?AU

      • Next load in sequence
```

## PDF Page 499

```
Loop Example Cycle 12
         !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
            !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
              *    +I       -.     .   L*       *      M    *.       +FN2*    3F
              *    4R+SI    -T    -.   -U       U                    +FN2U    3F
              *    9I       -T     .   L*       :                    +FN2:    ;Y#    ZT
              U    +I       -.     .   L*       Z     *.    **       9AFBY*   ;Y#    [.       4&?A*
              U    4R+SI    -T    -.   -U       ]                    9AFBYU   ;Y#    ]U       4&?AU
              U    9I       -T     .   L*       [                    9AFBY:   3F
         O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
            NES/   B+S/ VC#W CT     a3         aQ     E3    EQ       RF</I
                   A22*  3F                                         +I         -.    .         L*
                   A22U  3F                                         4R+SI      -T    -.        -U
                   A22:  3F                                         9I         -T    .         L*
              U    4&?A* ;Y# 4&?A2 4B[.C La-UE                      9Rc!       L*    L*        d[
              :    4&?AU ;Y# 4&?A2 4B]UC La-UE                      c3eI       L*   +FFJ
         O/cE#A/B*B/#C8A*#A+AC#
          !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
              "#     $%    =C +FN2:           4&?AU

  • Why don’t we issue the third multiply? Load3 is completing, who is waiting?
```

## PDF Page 500

```
Loop Example Cycle 13
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *      M    *.       +FN2*    3F
          *    4R+SI    -T    -.   -U       U                    +FN2U    3F
          *    9I       -T     .   L*       :                    +FN2:    3F
          U    +I       -.     .   L*       ;     *.    **       9AFBY*   ZY#    [.       4&?A*
          U    4R+SI    -T    -.   -U       ]                    9AFBYU   ZY#    ]U       4&?AU
          U    9I       -T     .   L*       [                    9AFBY:   3F
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT     a3         aQ     E3    EQ       RF</I
               A22*  3F                                         +I         -.    .         L*
               A22U  3F                                         4R+SI      -T    -.        -U
               A22:  3F                                         9I         -T    .         L*
          *    4&?A* ZY# 4&?A2 4B[.C La-UE                      9Rc!       L*    L*        d[
          U    4&?AU ZY# 4&?A2 4B]UC La-UE                      c3eI       L*   +FFJ
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          "#     $%    =C 4B;TC           4&?AU

      • Why not issue the third store?
```

## PDF Page 501

```
Loop Example Cycle 14
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *      M    *.       +FN2*    3F
          *    4R+SI    -T    -.   -U       U     *T             +FN2U    3F
          *    9I       -T     .   L*       :                    +FN2:    3F
          U    +I       -.     .   L*       ;     *.    **       9AFBY*   ZY#    [.       4&?A*
          U    4R+SI    -T    -.   -U       ]                    9AFBYU   ZY#    ]U       4&?AU
          U    9I       -T     .   L*       [                    9AFBY:   3F
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT     a3         aQ     E3    EQ       RF</I
               A22*  3F                                         +I         -.    .         L*
               A22U  3F                                         4R+SI      -T    -.        -U
               A22:  3F                                         9I         -T    .         L*
          .    4&?A* ZY# 4&?A2 4B[.C La-UE                      9Rc!       L*    L*        d[
          *    4&?AU ZY# 4&?A2 4B]UC La-UE                      c3eI       L*   +FFJ
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          "#     $#    =C 4B;TC           4&?AU

      • Mult1 is completing. Who is waiting?
```

## PDF Page 502

```
Loop Example Cycle 15
     Instruction status:
     !"#ABC'AEF"*#A+AC#I*                        Exec 0BEA/
                                                 -./' Write
        ITER !"#AB&DAEF"
        !N-O Instruction      3j    Qk     Issue RFSTO/#C8A
                                           !##C/ CompResult                Busy ;<<B
                                                                           VC#W Addr        Fu
                                                                                            =C
          *1   LD
               +I       F0
                        -.     .0   R1
                                    L*       *1     M    *.       Load1
                                                                  +FN2*    Yes
                                                                           3F     80
          *1   MULTD
               4R+SI    F4
                        -T    F0
                              -.    F2
                                    -U       U2    *T    *9       Load2
                                                                  +FN2U    No
                                                                           3F
          *    :I       -T     .    L*       ;     *9             Load3
                                                                  +FN2;    No
                                                                           3F
          U    +I       -.     .    L*       Y     *.    **       Store1
                                                                  :AFBZ*   No
                                                                           [Z#   ?.      ]?.ABLU
          U    4R+SI    -T    -.    -U       C     *9             Store2
                                                                  :AFBZU   No
                                                                           [Z#   CU       4&aAU
          U    :I       -T     .    L*       ?                    Store3
                                                                  :AFBZ;   No
                                                                           3F
     Reservation Stations:
     O/#/B>+AEF"*?A+AEF"#I                  S1
                                            ?@     S2
                                                   ?A    RS
                                                         O?*
        Time
        NES/   Name VC#W
               B+S/  Busy CT
                           Op    Vj
                                 a3         Vk
                                            aQ     Qj
                                                   E3    Qk
                                                         EQ       Code:
                                                                  RF</I
               Add1
               E22*   No
                      3F                                         LD
                                                                 +I         F0
                                                                            -.    .0        R1
                                                                                            L*
               Add2
               E22U   No
                      3F                                         MULTD
                                                                 4R+SI      F4
                                                                            -T    F0
                                                                                  -.        F2
                                                                                            -U
               Add3
               E22;   No
                      3F                                         SD
                                                                 :I         F4
                                                                            -T    .0        R1
                                                                                            L*
               Mult1 [Z#
               4&aA* Yes 4&aA2
                          Multd Lc-.d Lc-Ud
                                      R(F2) Load1                SUBI
                                                                 :Re!       R1
                                                                            L*    R1
                                                                                  L*        #8
                                                                                            I?
          .    Mult2 [Z#
               4&aAU  No 4&aA2 4]CUA Lc-Ud                       BNEZ
                                                                 e3JK       R1
                                                                            L*   Loop
                                                                                 +FFi
     Register result status
     O/cE#A/B*B/#C8A*#A+AC#
      Clock
      !"#$%      R1
                 !"           F0 =A
                              =d F2         F4 =I
                                            =e F6 =g
                                                  F8             F10 =@A
                                                                 =@d F12         ...
                                                                                 KKK       F30
                                                                                           =id
           2
          "#     80
                 $%    Fu 4]YTA
                       =C Load1            Mult1
                                           4&aAU

      • Mult2 completing. Who is waiting? Issue the third multiply.
```

## PDF Page 503

```
Loop Example Cycle 16
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *      M    *.       +FN2*    3F
          *    4R+SI    -T    -.   -U       U     *T    *9       +FN2U    3F
          *    :I       -T     .   L*       ;     *9
                                                   1    *Y       +FN2;    3F
          U    +I       -.     .   L*       Y      6
                                                  *.    **       :AFBZ*   3F
          U    4R+SI    -T    -.   -U       [     *9    *Y       :AFBZU   ?Z#    [U     ][UABLU
          U    :I       -T     .   L*       C     *Y             :AFBZ;   ?Z#    YT      4&aA*
     O/#/B>+AEF"*?A+AEF"#I                 ?@     ?A    O?*
        NES/   B+S/ VC#W CT     a3         aQ     E3    EQ       RF</I
               E22*  3F                                         +I         -.    .         L*
               E22U  3F                                         4R+SI      -T    -.        -U
               E22;  3F                                         :I         -T    .         L*
          T    4&aA* ?Z# 4&aA2 Lc-.d Lc-Ud                      :Re!       L*    L*        IC
               4&aAU 3F                                         e3JK       L*   +FFi
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          "#     #$    =C 4]YTA           4&aA*
```

## PDF Page 504

```
Loop Example Cycle 17
     !"#ABC'AEF"*#A+AC#I*                       -./' 0BEA/
        !N-O !"#AB&DAEF"      3    Q      !##C/ RFSTO/#C8A                VC#W ;<<B        =C
          *    +I       -.     .   L*       *      M    *.       +FN2*    3F
          *    4R+SI    -T    -.   -U       U     *T    *9       +FN2U    3F
          *    :I       -T     .   L*       ;     *9
                                                   1    *Y
                                                        17       +FN2;    3F
          U    +I       -.     .   L*       Y      6
                                                  *.    **       :AFBZ*   3F
          U    4R+SI    -T    -.   -U       [     *9    *Y       :AFBZU   3F
          U    :I       -T     .   L*       ?     *Y
                                                  1     *[       :AFBZ;   ]Z#    YT      4&AA*
     O/#/B>+AEF"*?A+AEF"#I                         7
                                           ?@     ?A    O?*
        NES/   B+S/ VC#W CT     a3         aQ     E3    EQ       RF</I
               B22*  3F                                         +I         -.    .         L*
               B22U  3F                                         4R+SI      -T    -.        -U
               B22;  3F                                         :I         -T    .         L*
          ;    4&AA* ]Z# 4&AA2 LC-.a LC-Ua                      :RE!       L*    L*        c?
               4&AAU 3F                                         E3de       L*   +FFI
     O/cE#A/B*B/#C8A*#A+AC#
      !"#$%      !"           =d   =A      =e     =I    =g       =@d =@A        KKK       =id
          "#     $%    =C 4JYTK           4&AA*

     • Once again: In-order issue, out-of-order execution and out-of-
       order completion
```

## PDF Page 505

```
Overlapping Loop Iterations in TA
• Register renaming
  – Dynamic loop unrolling
  – Multiple iterations use different physical registers
```

## PDF Page 506

```
Advantages of TA
• Distributed hazard detection logic
  – RS + CDB allow release of results to multiple
    instructions that may need a value
• Elimination of WAR and WAW stalls
```

## PDF Page 507

```
Disadvantages of TA
• Complexity
  – Large amount of hardware
  – Many stores to buffers at high speed
  – Complex control logic
```

## PDF Page 508

```
Disadvantages of TA
• Performance limited by Common Data Bus
  – Each CDB must go to multiple functional units
    Þ high capacitance, high wiring density
  – Only one functional units can complete per cycle!
     • Multiple CDBs Þ more FU logic for parallel stores
```

## PDF Page 509

```
Dynamic Memory Disambiguation
• WAR and WAW hazards are eliminated by Tomasulo’s
  algorithm through register renaming
   – This is easy to do since the names are exposed!
• What if two instructions share the same memory address?

      lw     f1, 40(x6)
      sw     f4, 64(x3)

• What if 40(x6) = 64(x3)?
```

## PDF Page 510

```
Dynamic Memory Disambiguation
• WAR hazard if the load and store are re-ordered
  dynamically at run-time
     lw f1, 40(x6)
     sw f4, 64(x3)
• RAW hazard if the original order is reversed at
  compile time
     sw f4, 64(x3)
     lw f1, 40(x6)
```

## PDF Page 511

```
Dynamic Memory Disambiguation
• Loads from the same effective address (EA) can
  proceed out of order relative to one another
• When loads and stores share the same EA
  – Later instructions must wait until earlier ones
    complete
• How do we know? Calculate EA in program order
  – Loads: check the store buffer for the same EA
  – Stores: check both load and store buffers
```

## PDF Page 512

```
Next Time
• Speculation!
```


# Lecture 11
_PDF pages 513–541._

## PDF Page 513

```
                            ECSE 425 Lecture 11
                           Hardware Speculation
                               H&P Chapter 3
he Signature,
 Arms, or Shield
cations
 tant that the full
y signature (the shield
 ordmark) appear on
                                 © Brett H. Meyer
cover of brochures, fly-
s, newsletters, and
```

## PDF Page 514

```
This Time
• Hardware speculation
  – Tomasulo’s Algorithm ++
```

## PDF Page 515

```
Dynamic Scheduling
• In-order Dispatch
  – Fetch instructions in program order
  – Dispatch instructions to reservation
    stations in program order
```

![page 515 image](images/img-515-829.png)

## PDF Page 516

```
Dynamic Scheduling
• Out-of-order Issue and Completion
  – Issue from reservation stations to execution units out
    of order
  – Write-back out of order
```

![page 516 image](images/img-516-830.png)

## PDF Page 517

```
Dynamic Scheduling
• When a branch is encountered
  – Make a prediction, fetch, and dispatch instructions
  – Don’t issue instructions until branch is resolved
```

## PDF Page 518

```
Limitations of Dynamic Scheduling
• During branch resolution
  – We can fetch and issue instructions
  – But we can’t execute them
• If we allow instructions to execute, we risk
  – Modifying processor state with instructions that
    should not execute (violating data flow)
• Branch prediction exposes some ILP, and hides
  some latency, but we can do better!
```

## PDF Page 519

```
Dynamic Scheduling with Speculation
• Predict branches
  – Often, make a series of predictions
• Assume the predictions are correct
  – And allow instructions to speculatively execute
  – Use speculative results to allow further speculation
```

## PDF Page 520

```
Dynamic Scheduling with Speculation
• Misprediction?
  – Identify instructions that shouldn’t have executed
  – Preserve data flow by undoing their execution
```

## PDF Page 521

```
Requirements of Hardware Speculation
• Preserve data flow
  – Violation means the program gets the wrong result
  – Prevent state update until branches are resolved
```

## PDF Page 522

```
Requirements of Hardware Speculation
• We need to to isolate speculative state from
  committed state (which can’t be undone)
  – Only commit state changes when we know they
    definitely occur
• Solution: a new stage, and a new structure
  – Speculative instructions wait to be committed, in-
    order in the re-order buffer (ROB)
  – The ROB forwards results, but bypasses the RF
```

## PDF Page 523

```
New Stage: Instruction Commit
• Execute out-of-order but commit in-order
  – Prevents any irrecoverable action (i.e., state update)
    until branches are resolved
• When a branch is resolved, dependent
  instructions are no longer speculative
  – Correct prediction? Instructions write registers/mem
  – Misprediction? Flush instructions, re-start instruction
    fetch at the correct target instruction
```

## PDF Page 524

```
New Stage: Instruction Commit
• Instructions may finish execution considerably
  before they are ready to commit
• Commit when the result is ready, and all earlier
  instructions have committed
```

## PDF Page 525

```
Tomasulo’s Algorithm ++

                                        © Elsevier 2019
```

![page 525 image](images/img-525-831.png)

## PDF Page 526

```
New Structure: Re-order Buffer (ROB)
• Re-order buffer holds                             © Elsevier 2019

  uncommitted results
   – CDB writes to RS and ROB, not RF
   – RF is updated only when the
     instruction commits
• ROB replaces the store buffers
   – Memory is updated only when
     stores commit
```

![page 526 image](images/img-526-832.png)

## PDF Page 527

```
New Structure: Re-order Buffer (ROB)
• The ROB forwards to speculative instructions
  – ROB takes over register renaming from the
    reservation stations
• Reservation stations still buffer instructions
  between dispatch and execution
```

## PDF Page 528

```
Speculative Tomasulo’s Algorithm
1. Dispatch—get instruction                          © Elsevier 2019

   from instruction queue
  – Check for structural hazards
  – If RS and ROB slot free:
     • Send instruction
     • Send operands
     • Send ROB no. for destination
  – Otherwise, stall!
```

![page 528 image](images/img-528-833.png)

## PDF Page 529

```
Speculative Tomasulo’s Algorithm
2. Execution—operate on                               © Elsevier 2019

   operands (EX)
  – Check for data hazards
  – Not ready?
     • Watch CDB for result
  – When both operands are
    ready, issue and execute
```

![page 529 image](images/img-529-834.png)

## PDF Page 530

```
Speculative Tomasulo’s Algorithm
3. Write result—finish                              © Elsevier 2019

   execution (WB)
   – Write to CDB, to all waiting
     functional units, ROB
   – Release the reservation
     station
```

![page 530 image](images/img-530-835.png)

## PDF Page 531

```
Speculative Tomasulo’s Algorithm
4. Commit—update register                         © Elsevier 2019

   with ROB result
  – When the instruction is at the
    head of the ROB, and
  – When the result is present,
    update RF (or store to
    memory), and
  – Then release ROB entry
  – Mispredicted branches flush
    ROB and instruction queue
```

![page 531 image](images/img-531-836.png)

## PDF Page 532

```
Reorder Buffer State
     ROB
     Entry       Busy       Instruction                    State               Dest      Value
     1           no         L.D. F6,34(R2)                 Commit              F6        Mem[34+Regs[R2]]
     2           yes        MUL.D F0,F6,F4                 Write result        F0        #1 x Regs[F4]
     3           yes        DIV.D F10,F0,F6                Execute             F10

     Reservation Stations
     Name    Busy           Op           Vj                          Vk                          Qj         Qk   Dest
     Mult1   no             MUL.D        Mem[34+Regs[R2]]            Regs[F4]                                    #2
     Mult2   yes            DIV.D                                    Mem[34+Regs[R2]]            #2              #3

     FP Register Status
     Field            F0    F1      F2        F3      F4       F5         F6        F7     F8          F9        F10

     Reorder #        2                                                                                          3

     Busy             yes   no      no        no      no       no         no        no     no          no        yes
```

## PDF Page 533

```
Overhead of Misspeculation
• Speculation increases IPC dramatically
                                                                             3.8 AdvancedIssuesinModernSuperscalarProcessors ■ 2

• Branch misprediction                         45%

  leads to instruction                         40%

                                               35%

  misspeculation                               30%

                              Misspeculation
                                               25%

• The overhead can be                          20%

                                               15%

  massive!                                     10%

                                               5%

                                               0%
                                                      ip        r        c        cf      ty            e        im        id        u         a
                                                     gz     vp       gc      1.         ra          is                     gr        pl    es
                                                     4.    5.       6.          m          f        w        sw        m         ap       m
                                                 16        17       17       18     18 6.
                                                                                                   up       1.        2.        3.        7.
                                                                                          c    w
                                                                                               8.           17        17        17    17
                                                                                                                            © Elsevier 2026
                                                                                              16

                     Figure3.27Thefractionofinstructionsthatareexecutedasaresultofmispeculationistypicallymuchhighe

                     integerprograms(theﬁrstﬁve)versusFPprograms(thelastﬁve).                                    21
```

## PDF Page 534

```
What about Precise Interrupts?
• Tomasulo’s Algorithm
  – In-order issue
  – Out-of-order execution
  – Out-of-order completion
  – Imprecise exceptions
• ROB provides a mechanism for ensuring precise
  exceptions
```

## PDF Page 535

```
When Speculation is Wrong
• HW speculation guesses which branch to take
• Guess right?
  – Commit the instructions that follow the branch
  – Until the next speculative branch is encountered
```

## PDF Page 536

```
When Speculation is Wrong
• Guess wrong?
  – Don’t commit the instructions that follow
• Instead, free all later ROB entries
  – And then re-start execution from correct branch
  – This means flushing the instruction queue, too
```

## PDF Page 537

```
Precise Exceptions and Speculation
• When an instruction requires exception handling:
  – Modify a status register in the ROB entry
  – Wait until the instruction is to commit to give control
    to the exception handler
```

## PDF Page 538

```
Precise Exceptions and Speculation
• When instruction speculation is correct
  – Exception is raised at commit and only earlier
    instructions have committed: precise exception
• When instruction speculation is incorrect
  – Instruction never commits, exception is flushed with
    the instruction: correct exception behavior
```

## PDF Page 539

```
Example: Add-scalar-to-vector
• Two complete loops issued
   – First two instructions have committed, freeing ROB
• If BNE is mispredicted, the following instructions
  never commit
```

![page 539 image](images/img-539-837.png)

## PDF Page 540

```
Example: Add-scalar-to-vector
• ROB executes in-order a simplified version of
  original codes
  – At this point, all results are ready
  – Actual computation was done speculatively
```

![page 540 image](images/img-540-838.png)

## PDF Page 541

```
Next Time
• There probably isn’t a next time!
```
