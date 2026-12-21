# Topic Taxonomy — Sorted CS & Tech Topics

Use this file during Phase 1 to pick, scope, and sequence a topic or a whole series. Topics are sorted from foundations upward (101 → 201 → 301), grouped into 14 domains. Every topic line gives the big idea, the visual anchor, and the default style from `references/channel-styles.md`.

## How to Pick a Topic

1. **Question test:** can you state it as one surprising question? "Why is a hash table O(1)?" beats "Hash tables".
2. **Visual-proof test:** is there a diagram, number, animation-able system, or live demo that makes the answer obvious? If not, pick a subtopic that has one.
3. **Promise test:** finish this sentence — "After this, you can predict / build / debug / explain ___." If you cannot, the scope is too vague.
4. **Demand test:** prefer questions people already type into search — "how does a CPU work", "why is my code slow", "how does HTTPS work", "what is a transformer", "why do databases need WAL".
5. **Depth tag:** 101 = no prerequisites, 201 = assumes one intro course, 301 = assumes a working developer. One deck stays inside one depth band.

| Domain | Depth range | Default style | Starter topic |
|---|---|---|---|
| 01 Foundations of computing | 101 | Chalkboard | How a bit becomes a program |
| 02 Programming languages | 101–201 | Terminal or Kinetic | How code runs: compiler, interpreter, JIT |
| 03 Algorithms & data structures | 101–301 | Intuition | Big-O, shown as a cost curve |
| 04 Computer architecture | 101–301 | Terminal | From transistor to CPU |
| 05 Operating systems | 201–301 | Chalkboard | What happens at a syscall |
| 06 Networking & the internet | 101–301 | Flat Vector or Cinema | What happens when you open a URL |
| 07 Databases & data systems | 201–301 | Chalkboard | Why databases use B-trees |
| 08 Distributed systems & cloud | 201–301 | Cinema or Paper Breakdown | What "eventual consistency" really means |
| 09 Security & cryptography | 101–301 | Chalkboard or Terminal | Public-key crypto without the math panic |
| 10 AI & machine learning | 101–301 | Intuition or Paper Breakdown | How gradient descent learns |
| 11 Theory & mathematics for CS | 101–301 | Intuition or Notebook | Turing machines and the halting problem |
| 12 Systems in the real world | 101–201 | Cinema or Flat Vector | How Git stores a commit |
| 13 Software craft & careers | 101–201 | Lecture Hall | Debugging as a scientific method |
| 14 History & people of computing | 101 | Editorial or Notebook | Ada Lovelace's first algorithm |

---

## 01. Foundations of Computing (101)

- **Bits and bytes** — Big idea: every value is a pattern of two symbols; meaning comes from interpretation. Visual: bit grid flipping between number, letter, colour, pixel. Style: Terminal.
- **Two's complement** — Big idea: subtraction is addition of a negative number without a separate sign bit. Visual: 8-bit odometer wrapping. Style: Terminal.
- **Floating point** — Big idea: real numbers are stored as sign × mantissa × exponent, so 0.1 + 0.2 ≠ 0.3. Visual: number line with gaps between representable floats. Style: Intuition or Notebook.
- **Character encoding** — Big idea: ASCII, code points, and UTF-8 are three different layers, and UTF-8 is a clever prefix code. Visual: byte table for "é" and an emoji. Style: Terminal.
- **Boolean logic** — Big idea: AND, OR, NOT, and XOR are enough to build every digital circuit. Visual: truth tables beside gate symbols. Style: Terminal or Chalkboard.
- **Logic gates to adders** — Big idea: half adders, full adders, and ripple-carry addition are built from gates alone. Visual: signal propagation across gates. Style: Terminal.
- **Turing machine** — Big idea: computation is a finite set of states plus an unbounded tape. Visual: tape head stepping through a binary increment. Style: Intuition or Chalkboard.
- **Lambda calculus** — Big idea: function abstraction and application alone can express computation. Visual: beta-reduction tree. Style: Intuition.
- **Information theory** — Big idea: information is the reduction of uncertainty, measured in bits; compression cannot beat entropy. Visual: entropy bar for skewed vs uniform distributions. Style: Intuition.
- **Computability and the halting problem** — Big idea: some questions no program can answer for every input. Visual: diagonalisation table. Style: Intuition or Chalkboard.
- **Von Neumann architecture** — Big idea: programs and data share memory, which is powerful and the source of many bugs. Visual: CPU–memory–I/O block diagram with the fetch loop. Style: Terminal.

## 02. Programming Languages (101–201)

- **Compiler vs interpreter vs JIT** — Big idea: the same language can be translated ahead of time, line by line, or halfway with a hot-path optimiser. Visual: pipeline comparison for C, Python, and JavaScript. Style: Kinetic.
- **How a program becomes tokens and a tree** — Big idea: lexer → parser → AST → semantics is the backbone of every language tool. Visual: source line splitting into a tree. Style: Terminal.
- **Memory model: stack vs heap** — Big idea: stack frames are cheap and scoped; heap allocation is flexible and costs a lifetime manager. Visual: growing stack next to fragmented heap blocks. Style: Terminal.
- **Pointers and references explained** — Big idea: a pointer is an address plus a type interpretation; most memory bugs are wrong lifetime or bounds. Visual: boxes with arrows between stack and heap. Style: Terminal.
- **Garbage collection** — Big idea: tracing collectors find live objects from roots; ref counting trades stalls for cycles. Visual: mark-sweep steps and a young/old generation diagram. Style: Intuition or Chalkboard.
- **Recursion and the call stack** — Big idea: recursion is a stack of pending work; the base case and the frame shape decide correctness. Visual: frame stack for factorial and a tree traversal. Style: Intuition.
- **Type systems** — Big idea: static vs dynamic and nominal vs structural types decide when errors appear and how code composes. Visual: matrix of checks passing or failing at compile vs run time. Style: Lecture Hall.
- **Functional programming** — Big idea: pure functions and immutable data make state and composition explicit. Visual: data pipeline vs mutating loop. Style: Intuition or Notebook.
- **Concurrency models** — Big idea: threads share memory, actors share messages, async tasks share an event loop; each picks a different hazard. Visual: three-side timeline diagram. Style: Chalkboard.
- **How async/await works under the hood** — Big idea: a scheduler polls futures on an event loop; async does not create threads. Visual: event-loop queue with pending futures. Style: Kinetic or Terminal.
- **Regex engines: NFA vs backtracking** — Big idea: Thompson NFA runs in linear time; backtracking engines are fast on average and can blow up exponentially. Visual: catastrophic backtracking curve. Style: Intuition.
- **Build systems and caching** — Big idea: a DAG of outputs and inputs lets you rebuild only what changed. Visual: dependency graph with dirty nodes. Style: Kinetic.

## 03. Algorithms & Data Structures (101–301)

- **Big-O intuition** — Big idea: Big-O describes how cost grows, not how many operations a machine runs. Visual: growth curves for n, n log n, n², 2ⁿ. Style: Intuition.
- **Arrays, dynamic arrays, and amortised cost** — Big idea: doubling capacity makes appends O(1) amortised. Visual: capacity timeline with copy spikes. Style: Terminal or Intuition.
- **Linked lists and cache reality** — Big idea: pointer chasing can lose to an array even when the textbook says the list is better. Visual: memory-layout diagram. Style: Terminal.
- **Hash tables** — Big idea: a hash maps keys to buckets; collisions and load factor decide behaviour. Visual: bucket array with chained probe. Style: Intuition.
- **Binary search and invariants** — Big idea: correct binary search is an invariant over a half-open range, not a guessing game. Visual: shrinking interval with boundary markers. Style: Intuition.
- **Trees, tries, and balanced search** — Big idea: height controls cost, so balancing keeps operations logarithmic. Visual: rotations and a trie for a word set. Style: Intuition.
- **Heaps and priority queues** — Big idea: a heap keeps the minimum at the root while staying a complete array. Visual: array ↔ tree correspondence. Style: Intuition.
- **Graph traversal: BFS and DFS** — Big idea: queue gives shortest hops, stack gives depth; both are frontier discipline. Visual: exploration animation on a grid. Style: Intuition.
- **Dijkstra and A*** — Big idea: expanding the cheapest frontier proves shortest paths for non-negative weights; a heuristic steers it. Visual: frontier cloud on a map. Style: Intuition.
- **Minimum spanning trees** — Big idea: greedily adding the cheapest safe edge connects everything at minimum total cost. Visual: Kruskal edge-by-edge on a small graph. Style: Notebook.
- **Dynamic programming** — Big idea: memoising overlapping subproblems turns exponential recursion into a table. Visual: recursion tree collapsing into a grid. Style: Intuition.
- **Sorting algorithms and their real costs** — Big idea: comparison sorts are Ω(n log n), but locality and data distribution decide the winner in practice. Visual: bar-swap animation plus a timing chart. Style: Intuition.
- **P vs NP and NP-completeness** — Big idea: many hard problems reduce to one another, so one fast solver would solve all. Visual: reduction chain from SAT to TSP. Style: Intuition or Notebook.
- **Randomised algorithms** — Big idea: randomness can buy simplicity and speed with a small, quantified failure chance. Visual: QuickSort pivot luck distribution. Style: Intuition.
- **Compression: Huffman and LZ** — Big idea: frequent symbols get short codes; repeated substrings become back-references. Visual: tree for Huffman and a sliding-window diagram. Style: Notebook.
- **String matching: KMP and rolling hashes** — Big idea: reuse the mismatch information you already computed. Visual: prefix-function table filling. Style: Intuition.

## 04. Computer Architecture and Hardware (101–301)

- **From transistor to logic gate** — Big idea: a transistor is a voltage-controlled switch; CMOS pairs make logic restore clean levels. Visual: inverter and NAND from transistors. Style: Terminal.
- **The clock and synchronous design** — Big idea: a clock turns combinational logic into a sequence of stable steps. Visual: timing diagram with setup and hold margins. Style: Terminal.
- **Registers, the program counter, and fetch-decode-execute** — Big idea: a CPU loops over a tiny state machine. Visual: datapath with an instruction flowing through. Style: Terminal.
- **Pipelining and hazards** — Big idea: overlapping stages raises throughput; data and control hazards require forwarding and stalls. Visual: pipeline space-time chart. Style: Terminal or Chalkboard.
- **Branch prediction and speculation** — Big idea: modern CPUs guess branches and execute ahead; a wrong guess flushes work. Visual: taken/not-taken history and misprediction penalty. Style: Terminal.
- **Speculative execution attacks** — Big idea: Spectre and Meltdown turn microarchitectural side effects into data leaks. Visual: cache timing side channel diagram. Style: Cinema or Terminal.
- **The memory hierarchy and caches** — Big idea: small, fast, close memory hides slow, large, far memory; locality is the currency. Visual: latency pyramid plus walking a matrix by rows vs columns. Style: Terminal or Intuition.
- **Cache associativity and replacement** — Big idea: set-associative caches trade conflict misses against comparator cost; thrashing is predictability exploited badly. Visual: sets and ways with an access sequence. Style: Intuition.
- **RISC vs CISC** — Big idea: the instruction set is a contract between compilers and hardware; modern CISC cores decode to RISC-like micro-ops. Visual: instruction decoding layers. Style: Chalkboard.
- **GPU architecture** — Big idea: thousands of simple lanes amortise control over data-parallel work. Visual: SIMT warp executing in lockstep with masked lanes. Style: Terminal or Intuition.
- **SIMD and vector instructions** — Big idea: one instruction operating on many values is how CPUs exploit data parallelism. Visual: scalar vs vector lanes on an array. Style: Terminal.
- **Storage: HDD, SSD, and NVMe** — Big idea: latency spans microseconds to milliseconds; random vs sequential access changes everything. Visual: log-scale latency chart. Style: Kinetic.
- **How a chip is made** — Big idea: photolithography, layers, yield, and packaging turn a design into silicon at enormous fixed cost. Visual: wafer-to-die process flow. Style: Cinema or Flat Vector.
- **How a computer boots** — Big idea: firmware initialises hardware, finds a bootloader, loads a kernel, mounts a root filesystem, starts user space. Visual: boot chain flow. Style: Terminal.

## 05. Operating Systems and Runtime (201–301)

- **Processes, threads, and address spaces** — Big idea: a process owns memory and resources; threads share them and therefore share hazards. Visual: two address spaces with shared thread stacks highlighted. Style: Chalkboard.
- **System calls and user/kernel mode** — Big idea: the kernel exposes controlled entry points so user code cannot touch hardware directly. Visual: privilege ring crossing on `read()`. Style: Terminal.
- **Context switching and schedulers** — Big idea: the OS saves one thread's state and restores another; the scheduler picks who runs next. Visual: run queue and timeline with preemption. Style: Chalkboard.
- **Virtual memory and paging** — Big idea: every process sees a private flat address space mapped by page tables to physical frames. Visual: virtual → page table → physical frame walk. Style: Chalkboard or Intuition.
- **TLB and page faults** — Big idea: a small translation cache hides page-table walks; faults let the OS fill pages on demand. Visual: TLB hit/miss flow and a minor vs major fault. Style: Terminal.
- **Memory allocators** — Big idea: malloc strategies trade fragmentation, speed, and thread safety. Visual: heap arena with free lists and coalescing. Style: Terminal.
- **Filesystems and journaling** — Big idea: filesystems organise blocks into inodes and directories; journals keep metadata consistent after a crash. Visual: inode → data blocks and a journal write. Style: Chalkboard.
- **Containers vs virtual machines** — Big idea: VMs virtualise hardware; containers share the kernel and isolate with namespaces and cgroups. Visual: layer stack side by side. Style: Flat Vector.
- **The Linux boot process** — Big idea: from power-on to login is a chain of increasingly capable programs. Visual: timeline with firmware, bootloader, kernel, init, systemd. Style: Terminal.
- **eBPF and observability in the kernel** — Big idea: safe, verified programs can run in kernel events without rebuilding the kernel. Visual: hook points on syscalls and network paths. Style: Kinetic.
- **Async I/O and event loops** — Big idea: one thread multiplexes thousands of sockets with epoll/kqueue readiness notifications. Visual: readiness queue vs thread-per-connection. Style: Chalkboard.
- **Deadlocks and concurrency primitives** — Big idea: locks, condition variables, and atomics map to the four Coffman conditions; prevention is design. Visual: resource-wait cycle. Style: Chalkboard.

## 06. Networking and the Internet (101–301)

- **What happens when you open a URL** — Big idea: DNS, TCP/TLS, HTTP, and rendering compose into one request. Visual: end-to-end sequence diagram. Style: Flat Vector.
- **Packets, frames, and the layered model** — Big idea: layers hide each other's details; encapsulation is the core trick. Visual: packet nested headers. Style: Chalkboard.
- **IP addresses, subnets, and routing** — Big idea: routers forward by longest-prefix match; the internet is a network of networks. Visual: routing table and TTL hop path. Style: Chalkboard.
- **DNS** — Big idea: a hierarchical, cached, distributed database turns names into addresses. Visual: recursive resolver talking to root, TLD, authoritative. Style: Flat Vector.
- **TCP: reliability and congestion control** — Big idea: sequence numbers and acknowledgements build reliability; congestion control probes capacity without collapsing the network. Visual: TCP sawtooth over packet loss. Style: Chalkboard or Intuition.
- **UDP and why real-time media uses it** — Big idea: dropping late data is better than waiting for it. Visual: head-of-line blocking comparison. Style: Kinetic.
- **TLS and the HTTPS handshake** — Big idea: asymmetric crypto authenticates a key exchange; symmetric crypto carries the traffic. Visual: handshake message sequence. Style: Chalkboard.
- **HTTP/1.1, HTTP/2, and HTTP/3** — Big idea: each generation removes a different bottleneck: connection reuse, multiplexing, then head-of-line blocking over QUIC. Visual: three timelines for the same page. Style: Kinetic.
- **QUIC** — Big idea: transport in user space over UDP with streams, 1-RTT handshakes, and connection migration. Visual: packet/stream diagram. Style: Paper Breakdown or Kinetic.
- **WebSockets and server-sent events** — Big idea: push over a long-lived connection has different costs from polling. Visual: polling vs SSE vs WebSocket timelines. Style: Kinetic.
- **BGP and internet outages** — Big idea: the internet routes by policy and trust, so a misconfiguration can remove a network from view. Visual: AS-level path and withdrawal propagation. Style: Cinema.
- **CDNs and edge caching** — Big idea: serving bytes near users cuts latency and absorbs traffic. Visual: origin → edge → user map. Style: Flat Vector.
- **NAT and how your home network works** — Big idea: one public address multiplexes private hosts by port. Visual: translation table. Style: Chalkboard.
- **Wi-Fi and the radio problem** — Big idea: shared spectrum is a collision domain solved by sensing and backoff. Visual: channel contention timeline. Style: Flat Vector.

## 07. Databases and Data Systems (201–301)

- **The relational model** — Big idea: relations, tuples, and declarative queries separate logical data from physical storage. Visual: tables joined by keys. Style: Lecture Hall.
- **SQL query planning** — Big idea: the planner rewrites your declarative query into a physical tree, and statistics decide the plan. Visual: logical plan → physical plan tree. Style: Chalkboard.
- **Indexes and B-trees** — Big idea: B-trees keep keys sorted in page-sized nodes so a lookup is a few disk page reads. Visual: tree with page nodes and a lookup path. Style: Chalkboard.
- **LSM-trees and write-optimised storage** — Big idea: buffer writes in a log and merge sorted runs; compaction trades write speed for read and space amplification. Visual: WAL → memtable → SSTables merge. Style: Chalkboard.
- **ACID transactions and isolation levels** — Big idea: isolation levels are different promises about concurrent visibility, not magic. Visual: interleaved timelines for dirty read, non-repeatable read, phantom, write skew. Style: Chalkboard.
- **MVCC** — Big idea: readers see a consistent snapshot while writers create new versions, so reads do not block writes. Visual: tuple version chain with transaction snapshots. Style: Paper Breakdown.
- **Write-ahead logging and crash recovery** — Big idea: durable state is reached by replaying a log after a crash. Visual: buffer pool flush vs log flush timeline. Style: Chalkboard.
- **Replication** — Big idea: copies improve read scale and availability, but lag creates anomalies. Visual: primary → replicas with replication lag. Style: Flat Vector.
- **Sharding and partition keys** — Big idea: partitioning gives horizontal scale and makes cross-partition transactions hard. Visual: hash ring and hot partition. Style: Flat Vector.
- **CAP and PACELC** — Big idea: under a partition you choose between consistency and availability; without one you still trade latency and consistency. Visual: decision matrix. Style: Paper Breakdown.
- **Vector databases and ANN search** — Big idea: approximate nearest-neighbour indexes trade exactness for speed using graphs, lists, or quantisation. Visual: HNSW layers with greedy search path. Style: Paper Breakdown.
- **SQL vs NoSQL, honestly** — Big idea: the real choice is the data model and access pattern, not a religion. Visual: access-pattern decision tree. Style: Kinetic.
- **How a SQL query runs end to end** — Big idea: parse → plan → execute → log → return; every step has a cost. Visual: flow with row counts and timing. Style: Chalkboard.

## 08. Distributed Systems and Cloud (201–301)

- **Why distributed systems are hard** — Big idea: partial failure, unreliable networks, and clocks that disagree break assumptions. Visual: one node thinking another is dead while it is alive. Style: Cinema or Chalkboard.
- **Replication and quorums** — Big idea: write and read majorities overlap, so a reader always meets the latest write. Visual: quorum intersection sets. Style: Intuition.
- **Consensus: Paxos and Raft** — Big idea: agreement over an unreliable network is possible with majority votes and a log; Raft makes it understandable. Visual: Raft leader election and log replication. Style: Paper Breakdown.
- **Two-phase commit vs sagas** — Big idea: atomic commit across services needs coordination; sagas trade isolation for compensations. Visual: coordinator and participant state machine. Style: Chalkboard.
- **Idempotency and the exactly-once myth** — Big idea: networks duplicate and drop messages, so you build effectively-once processing with idempotent operations. Visual: retry with and without idempotency keys. Style: Flat Vector or Kinetic.
- **Message queues, logs, and backpressure** — Big idea: a durable log decouples producers from consumers; bounded buffers push back. Visual: Kafka-style log with consumer offsets. Style: Chalkboard.
- **Caching strategies and invalidation** — Big idea: cache-aside, write-through, and TTL each shift where stale data can appear. Visual: read/write paths around cache and database. Style: Flat Vector.
- **Rate limiting algorithms** — Big idea: token bucket, leaky bucket, and sliding window trade bursts for smoothness. Visual: token bucket draining and refilling. Style: Kinetic.
- **Microservices vs monoliths** — Big idea: services trade runtime isolation for operational and transaction complexity. Visual: architecture comparison diagram. Style: Lecture Hall.
- **Kubernetes in one map** — Big idea: declarative desired state plus a control loop reconciles reality. Visual: control plane and node components with reconcile loop. Style: Flat Vector.
- **Serverless and cold starts** — Big idea: scale-to-zero shifts cost onto startup latency and execution limits. Visual: request arrival vs instance warm-up. Style: Kinetic.
- **Observability: metrics, logs, traces** — Big idea: the three signals answer different questions; SLOs tie them to user pain. Visual: one request traced across services. Style: Flat Vector.
- **Fault injection and chaos engineering** — Big idea: you learn failure modes by testing them deliberately under controlled blast radius. Visual: steady-state hypothesis vs experiment. Style: Cinema.

## 09. Security and Cryptography (101–301)

- **Symmetric encryption and block ciphers** — Big idea: one shared key encrypts and decrypts; modes of operation decide safety, not the cipher name alone. Visual: ECB pattern leak vs CBC/CTR. Style: Chalkboard.
- **Public-key cryptography** — Big idea: a key pair lets anyone encrypt or verify while only the holder decrypts or signs. Visual: padlock vs signature key arrows. Style: Chalkboard.
- **Hashing, salts, and password storage** — Big idea: hashes are one-way fingerprints; slow, salted hashes make cracking expensive. Visual: rainbow table vs salted hash. Style: Terminal.
- **Digital signatures and certificates** — Big idea: signatures prove authorship and integrity; certificate chains bind names to keys through trust anchors. Visual: chain of trust tree. Style: Chalkboard.
- **The TLS handshake, step by step** — Big idea: authentication and key exchange happen before any application bytes. Visual: message sequence with key derivation. Style: Chalkboard.
- **Authentication vs authorisation: sessions, JWT, OAuth, OIDC** — Big idea: who you are, what you may do, and how you delegate are separate problems. Visual: token flow between user, client, auth server, resource server. Style: Flat Vector.
- **Buffer overflows and memory safety** — Big idea: unchecked writes corrupt adjacent memory, including control data. Visual: stack frame with saved return address overwritten. Style: Terminal.
- **XSS, CSRF, and SQL injection** — Big idea: three injection bugs with different trust boundaries; output encoding and parameterisation are the fixes. Visual: trust-boundary diagram. Style: Chalkboard.
- **Supply chain security** — Big idea: your build trusts dependencies, registries, and maintainers; provenance and lockfiles reduce that trust. Visual: dependency graph with a poisoned node. Style: Cinema.
- **Sandboxing and least privilege** — Big idea: contain the blast radius with capabilities, namespaces, and tokens that expire. Visual: ring of privilege and capability sets. Style: Flat Vector.
- **CTF mental models** — Big idea: reconnaissance, hypothesis, and one changed variable at a time beat guessing. Visual: challenge triage tree. Style: Terminal.
- **Famous vulnerabilities** — Big idea: Heartbleed (buffer over-read in OpenSSL heartbeat), Log4Shell (JNDI lookup in log messages), and the Therac-25 (software safety failures) each teach one durable lesson. Visual: timeline of cause → impact → fix. Style: Cinema.

## 10. AI and Machine Learning (101–301)

- **What "learning" means in ML** — Big idea: fit parameters to data by minimising a loss, then generalise to unseen data. Visual: curve fitting from underfit to overfit. Style: Intuition.
- **Gradient descent** — Big idea: follow the negative gradient in small steps; learning rate sets step size. Visual: contour landscape with step path. Style: Intuition.
- **Backpropagation from scratch** — Big idea: the chain rule computes every gradient in one backward pass. Visual: computation graph forward and reverse. Style: Intuition.
- **Overfitting, regularisation, and validation** — Big idea: the only honest measure is performance on data the model has not seen. Visual: train vs validation loss curves. Style: Lecture Hall.
- **Embeddings and vector search** — Big idea: meaning becomes geometry; similar things sit near each other. Visual: 2D projection of word or item clusters. Style: Intuition.
- **Tokenisation** — Big idea: language models see subword tokens, not words or characters, and tokenisation shapes costs and failures. Visual: token splits for unusual strings and code. Style: Kinetic.
- **Transformers and attention** — Big idea: attention lets every token weigh every other token in one parallel step. Visual: query-key-value matrix with attention weights. Style: Intuition.
- **How LLMs generate text** — Big idea: next-token probabilities sampled repeatedly, with temperature and top-p shaping the distribution. Visual: probability bar over the next tokens. Style: Intuition.
- **Retrieval-augmented generation (RAG)** — Big idea: retrieve grounded chunks, then generate with citations; evaluate retrieval separately from generation. Visual: query → retriever → reranker → generator pipeline. Style: Flat Vector or Paper Breakdown.
- **Diffusion models** — Big idea: learn to reverse small noise steps, then generate by denoising from noise. Visual: forward noising and reverse denoising frames. Style: Intuition.
- **RLHF and preference tuning** — Big idea: train a reward model from human comparisons and optimise a policy against it with a leash. Visual: policy → reward model → update loop. Style: Paper Breakdown.
- **Quantisation and inference optimisation** — Big idea: lower precision and better kernels trade memory and latency for small quality loss. Visual: memory footprint and throughput chart. Style: Kinetic or Paper Breakdown.
- **GPUs, CUDA, and why AI needs them** — Big idea: matrix multiplication maps to massive data parallelism and high-bandwidth memory. Visual: tiled matmul on SMs. Style: Terminal.
- **Evaluating models honestly** — Big idea: benchmarks leak, saturate, and measure the wrong thing; build a held-out task set and report uncertainty. Visual: benchmark vs real-world gap chart. Style: Paper Breakdown.
- **Agents and tool use** — Big idea: a model loops over observations, tool calls, and state with limits and verification. Visual: agent loop with step and budget limits. Style: Kinetic.

## 11. Theory and Mathematics for CS (101–301)

- **Discrete math for programmers** — Big idea: sets, logic, relations, and induction are the grammar of correctness proofs. Visual: proof by induction as falling dominoes. Style: Lecture Hall.
- **Graph theory** — Big idea: nodes and edges model networks, schedules, dependencies, and state spaces. Visual: small graph with matching, colouring, and shortest path. Style: Intuition.
- **Probability for algorithms** — Big idea: expected cost and failure probability are engineering quantities, not just math. Visual: distribution plus expected-value calculation. Style: Intuition.
- **Linear algebra for CS** — Big idea: vectors and matrices are transformations you can see. Visual: basis vectors transforming a grid. Style: Intuition.
- **Automata and regular languages** — Big idea: finite automata recognise exactly the regular languages; regex is a notation for them. Visual: DFA state diagram for a simple pattern. Style: Intuition or Notebook.
- **Information theory and entropy** — Big idea: entropy sets the limit of lossless compression and channel capacity sets the limit of reliable communication. Visual: code length vs symbol probability. Style: Intuition.
- **Complexity classes and reductions** — Big idea: hardness is relational; reductions transport difficulty between problems. Visual: map of classes and reduction arrows. Style: Intuition.
- **Church–Turing thesis** — Big idea: many very different models of computation define the same class of computable functions. Visual: three models side by side with a common output tape. Style: Editorial or Chalkboard.
- **Category theory for programmers** — Big idea: objects and morphisms capture composition shared by types, functions, and databases. Visual: commutative diagram. Style: Intuition.
- **Cryptography math: modular arithmetic and primes** — Big idea: RSA and Diffie–Hellman rest on one-way structure in modular arithmetic. Visual: clock arithmetic for small moduli. Style: Notebook.

## 12. Systems in the Real World (101–201)

- **How Git works under the hood** — Big idea: Git is a content-addressed filesystem of blobs, trees, and commits; branches are movable pointers. Visual: object graph for a branch and merge. Style: Terminal.
- **How SQLite works** — Big idea: a serverless, single-file database with pages, a B-tree, and a WAL; one of the most deployed programs on Earth. Visual: database file page map. Style: Chalkboard.
- **How a browser renders a page** — Big idea: HTML → DOM, CSS → CSSOM, layout, paint, composite; reflow is expensive. Visual: rendering pipeline with a layout tree. Style: Flat Vector.
- **How YouTube serves video** — Big idea: transcode a video into many bitrates and fragments, then let a CDN and adaptive bitrate streaming match the network. Visual: ladder of renditions and segment delivery. Style: Flat Vector.
- **How Google Search works** — Big idea: crawl, index, and rank; ranking blends relevance, quality, and query intent. Visual: crawl → index → retrieve → rank pipeline. Style: Flat Vector.
- **How Docker works** — Big idea: container images are layered filesystems; containers are isolated processes, not tiny VMs. Visual: image layers and overlay mount. Style: Terminal.
- **How a CDN routes a request** — Big idea: anycast and edge caches bring content close and absorb attacks. Visual: anycast map and cache hit path. Style: Flat Vector.
- **How certificates expire and break the internet** — Big idea: trust chains have dates; a missed renewal or expired root breaks devices that trust it. Visual: certificate validity timeline and client error path. Style: Cinema.
- **How Stripe-style payments avoid double charges** — Big idea: idempotency keys and ledgers make retries safe and audit every cent. Visual: request → idempotency store → ledger flow. Style: Flat Vector.
- **How an outage happens: a BGP story** — Big idea: one configuration change can withdraw a network's routes and cascade across services. Visual: route withdrawal propagation. Style: Cinema.
- **How modern CPUs execute one line of code** — Big idea: parse, compile, schedule, decode, predict, cache, retire; a single line is a whole stack. Visual: end-to-end latency budget chart. Style: Terminal.

## 13. Software Craft and Careers (101–201)

- **Debugging as a scientific method** — Big idea: reproduce, isolate, hypothesise, test one variable, then prove the fix. Visual: decision loop with a shrinking search space. Style: Lecture Hall.
- **The testing pyramid and what to test** — Big idea: many fast unit tests, fewer integration tests, a few end-to-end journeys. Visual: pyramid next to a cost/speed chart. Style: Lecture Hall.
- **Code review that catches bugs** — Big idea: review for correctness, boundaries, and intent; style belongs to tools. Visual: diff annotated with review questions. Style: Kinetic.
- **Design patterns and when not to use them** — Big idea: patterns name recurring forces; applying them without the force adds indirection. Visual: before/after complexity graph. Style: Lecture Hall.
- **Architecture decisions and ADRs** — Big idea: record context, options, decision, and consequences while they are fresh. Visual: decision record template. Style: Lecture Hall.
- **Technical debt as an option** — Big idea: debt is a deliberate loan against future speed with interest; track it like money. Visual: interest accumulation curve. Style: Kinetic.
- **Open source sustainability** — Big idea: critical infrastructure often rests on unpaid maintainers; funding and governance are engineering concerns. Visual: dependency graph with maintainer load. Style: Editorial.
- **How to prepare for CS interviews** — Big idea: practise explaining trade-offs aloud, not memorising solutions. Visual: skill map and a 90-day plan. Style: Lecture Hall.
- **Learning to read documentation** — Big idea: the spec is a primary source; read it with a question in hand. Visual: doc anatomy map. Style: Kinetic.
- **Build vs buy, honestly** — Big idea: total cost includes maintenance, security, and lock-in, not just build time. Visual: cost-over-time chart. Style: Lecture Hall.

## 14. History and People of Computing (101)

- **Ada Lovelace and the first algorithm** — Big idea: Note G described a method for computing Bernoulli numbers on Babbage's Analytical Engine — computation before the machine existed. Visual: timeline of the Analytical Engine and a flowchart of Note G. Style: Editorial or Notebook.
- **Alan Turing and the birth of computer science** — Big idea: the 1936 paper on computable numbers, the Turing machine, and the codebreaking legacy. Visual: Turing machine tape and state table. Style: Editorial.
- **Claude Shannon and the bit** — Big idea: 1937 showed Boolean algebra could design circuits; 1948 created information theory. Visual: relay switch → Boolean algebra → bit. Style: Editorial.
- **Grace Hopper and the compiler** — Big idea: machines can translate human-readable notation into machine code; standards and debugging culture followed. Visual: A-0 to COBOL timeline. Style: Editorial or Notebook.
- **The 1968 software crisis and structured programming** — Big idea: Dijkstra's letter against goto and the NATO conference reframed programming as disciplined design. Visual: spaghetti graph vs structured flow. Style: Chalkboard.
- **Unix, C, and the birth of portable systems** — Big idea: a small kernel, a file abstraction, pipes, and C made software portable across machines. Visual: Unix tree and pipe diagram. Style: Terminal or Chalkboard.
- **The women of ENIAC** — Big idea: the first general-purpose digital computer was programmed by six mathematicians who taught themselves the machine. Visual: patch-panel diagrams and a timeline. Style: Editorial.
- **Knuth and the art of computer programming** — Big idea: algorithms can be analysed with rigour and written as literature. Visual: big-O and MIX-style analysis. Style: Editorial.
- **Leslie Lamport and distributed time** — Big idea: logical clocks and temporal logic make distributed correctness provable. Visual: happens-before partial order diagram. Style: Editorial or Paper Breakdown.
- **From ARPANET to the web** — Big idea: packet switching, TCP/IP, then hypertext turned connected computers into a shared library. Visual: network timeline from 4 nodes to the web. Style: Cinema.
- **The rise of open source** — Big idea: licences and distributed collaboration turned shared code into infrastructure. Visual: timeline from GNU and Linux to modern foundations. Style: Editorial.
- **Famous bugs that shaped engineering** — Big idea: Therac-25, Ariane 5's overflow, the Y2K preparation, Heartbleed, and Log4Shell changed safety and security practice. Visual: cause-and-effect timeline. Style: Cinema.

---

## Ready-Made Series Arcs

Each arc is an ordered playlist. Episode 1 is the hook; episode 2 delivers the single most visual idea; the last episode connects everything to practice.

### A. "CS in 100 Seconds" — Kinetic · 8 short episodes
1. What a CPU actually does · 2. Big-O in 100 seconds · 3. How HTTPS works · 4. What a hash table is · 5. Git in 100 seconds · 6. What DNS does · 7. Compiler vs interpreter vs JIT · 8. Why your loop is slow (caches).

### B. "The Visual Intuition Series" — Intuition · 6 episodes
1. The matrix as a transformation · 2. Eigenvectors, visually · 3. Gradient descent on a landscape · 4. Backpropagation as a chain of blame · 5. Attention as a soft lookup table · 6. Fourier: signals as spinning circles.

### C. "From NAND to CPU" — Terminal · 7 episodes
1. Transistors as switches · 2. NAND gates and logic · 3. Building an adder · 4. Clock, registers, and memory · 5. The ALU · 6. Fetch–decode–execute · 7. From assembly to C.

### D. "How the Internet Really Works" — Flat Vector · 7 episodes
1. What happens when you open a URL · 2. Packets and IP · 3. DNS: the phone book · 4. TCP: reliability and congestion · 5. TLS: who are you talking to · 6. HTTP/2 and HTTP/3 · 7. BGP and CDN: how the world routes.

### E. "Inside the Database" — Chalkboard · 6 episodes
1. The relational model · 2. Why B-trees · 3. WAL and crash recovery · 4. Isolation levels as promises · 5. MVCC and snapshots · 6. Replication, sharding, and the CAP trade-off.

### F. "Operating Systems from Scratch" — Lecture Hall · 8 episodes
1. What an OS does · 2. Processes and threads · 3. Syscalls and privilege · 4. Scheduling · 5. Virtual memory · 6. Page faults and the TLB · 7. Filesystems · 8. Containers vs VMs.

### G. "ML from Zero" — Intuition → Paper Breakdown · 8 episodes
1. What learning means · 2. Gradient descent · 3. Backpropagation from scratch · 4. Overfitting and validation · 5. Embeddings · 6. Tokenisation · 7. Attention and transformers · 8. RAG and evaluation.

### H. "Security Field Guide" — Chalkboard / Terminal · 6 episodes
1. Symmetric vs public-key crypto · 2. How TLS really works · 3. Password hashing · 4. Buffer overflows · 5. XSS, CSRF, SQLi · 6. Supply chain and least privilege.

### I. "Systems War Stories" — Cinema · 6 episodes
1. The BGP outage that took a company offline · 2. Heartbleed and the cost of a missing bounds check · 3. Log4Shell: one log line, global impact · 4. Spectre and Meltdown: when speculation leaks · 5. Therac-25: when software kills · 6. How Stripe-style systems survive retries.

### J. "History in 60 Minutes" — Editorial · 6 episodes
1. Ada Lovelace's algorithm · 2. Turing and computability · 3. Shannon and the bit · 4. Hopper and the compiler · 5. Unix and C · 6. From ARPANET to the open web.

## First 20 Episodes — High-Demand Starter Shelf

| Rank | Title idea | Domain | Style | Format |
|---|---|---|---|---|
| 1 | What happens when you open a URL | 06 | Flat Vector | System teardown |
| 2 | Why your code is slow when it fits in RAM | 04 | Terminal | Intuition explainer |
| 3 | How HTTPS actually works | 09 | Chalkboard | System teardown |
| 4 | Big-O is not what you think | 03 | Intuition | Intuition explainer |
| 5 | How a CPU runs your code | 04 | Terminal | System teardown |
| 6 | Transformers and attention, visually | 10 | Intuition | Intuition explainer |
| 7 | How Git stores a commit | 12 | Terminal | System teardown |
| 8 | Why databases use B-trees | 07 | Chalkboard | Deep dive |
| 9 | What a syscall really does | 05 | Chalkboard | System teardown |
| 10 | Public-key crypto without the math panic | 09 | Notebook | Intuition explainer |
| 11 | TCP congestion control, step by step | 06 | Chalkboard | Deep dive |
| 12 | How backpropagation works | 10 | Intuition | Intuition explainer |
| 13 | Containers are not tiny VMs | 05 | Kinetic | Rapid-fire |
| 14 | Raft consensus in one page | 08 | Paper Breakdown | Paper breakdown |
| 15 | XSS, CSRF, SQLi in one map | 09 | Chalkboard | Comparison |
| 16 | The halting problem, truly explained | 01 | Intuition | Intuition explainer |
| 17 | Floating point and the 0.1 + 0.2 bug | 01 | Notebook | Intuition explainer |
| 18 | How a browser renders a page | 12 | Flat Vector | System teardown |
| 19 | How gradient descent learns | 10 | Intuition | Intuition explainer |
| 20 | Ada Lovelace's first algorithm | 14 | Editorial | History essay |
