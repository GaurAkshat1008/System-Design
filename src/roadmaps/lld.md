# LLD Roadmap: Basic to Expert

Nov 26, 2026 · @Akshat Gaur

## How to use this roadmap

You are done when you can take an unseen problem (e.g. "design Splitwise") and, in 60–90 minutes, produce clarified requirements, a clean class model, the right two or three patterns, thread-safe core logic, and running code with a demo or tests. The eight phases below build that up in order; most people at 3 YOE can finish them in about 6 weeks at 1 hour a day.

- **Phases 1–3 (Basic):** vocabulary and modelling. Skip ahead only if you can answer every question in them out loud.
- **Phases 4–5 (Intermediate):** patterns and concurrency, the two areas that separate SDE-1 from SDE-2 answers.
- **Phases 6–7 (Advanced):** the actual interview problems and the machine coding format.
- **Phase 8 (Expert):** what interviewers probe after your design works: extension, failure, testing, scale.

Each topic lists its subtopics as checkboxes, with one question per subtopic, followed by 2–3 topic-level questions. Tick a subtopic only when you can answer its question without notes. Write answers in C++ (the language you're most confident in for LLD); doing Phase 4 and the Phase 6 problems a second time in Java is optional practice for Java-heavy companies.

### What LLD rounds look like now

These patterns come from widely shared 2024–26 interview experiences at Indian product companies; verify a specific company on LeetCode Discuss or GeeksforGeeks interview experiences before its round.

| Format | Typical length | Where it shows up | What gets you hired |
| --- | --- | --- | --- |
| Machine coding | 90–120 min, sometimes take-home | Flipkart, Swiggy, Meesho, PhonePe, Uber, Razorpay, CRED, Zepto | Working, runnable code; clean separation; extensibility shown live |
| LLD discussion + partial code | 45–60 min | Amazon, Atlassian, Microsoft, Walmart, Intuit, most mid-size startups | Requirements, class diagram, key interfaces, core method coded |
| LLD inside a "design" round | 20–30 min of a 60 min round | Startups and Series B–C companies | Entities, APIs and one tricky flow, often mixed with HLD |
| Code review / extend existing code | 45–60 min | Atlassian, Uber, some fintechs | Spotting SOLID violations, refactoring safely, adding a feature |

Trends to plan for: concurrency follow-ups ("two users book the same seat") are now routine at SDE-2; interviewers expect you to drive requirements yourself; problems lean toward real product domains (payments, rate limiting, ride matching, inventory) over toy examples; and AI-era rounds increasingly reward explaining trade-offs over typing speed.

### The answer framework (use it for every problem)

1. **Clarify (5 min):** actors, core use cases, out-of-scope list, scale hints, and one or two edge cases. Write them down.
2. **Entities and relationships (10 min):** nouns become classes; mark has-a vs is-a; spot the enums and value objects.
3. **Interfaces and patterns (10 min):** define the contracts first (e.g. `PaymentStrategy`, `PricingRule`), then name the pattern and why.
4. **Core flows (5 min):** a sequence for the one or two flows that matter, including the failure path.
5. **Code (30–60 min):** models, then services, then an in-memory repository, then a driver or tests. Keep main logic out of `main`.
6. **Harden (5–10 min):** concurrency, validation, extension ("how would you add X?"), and what you would test.

## Phase 1 — OOP foundations (Basic, \~4 days)

Goal: explain each pillar with a real example from your own code, and pick the right relationship between two classes without hesitating.

### 1.1 Classes, objects and encapsulation

- [ ] Access modifiers and information hiding — Q: Why should `BankAccount.balance` be private if a getter exposes it anyway?
- [ ] Invariants and constructors — Q: How do you guarantee an `Order` can never exist with zero items?
- [ ] Immutability and value objects — Q: Model `Money` so that `100 INR + 5 USD` is impossible at compile time or construction time.

Topic questions:

1. Design a `Wallet` class whose balance can never go negative, even if a caller misuses it.
2. What is the difference between an entity (identity matters) and a value object (only data matters)? Give one of each from a ride-hailing app.
3. Refactor a class with ten public fields and no methods into a properly encapsulated one; what moves inside?

### 1.2 Inheritance vs composition

- [ ] Is-a vs has-a — Q: Is a `Square` a `Rectangle`? Explain where inheritance breaks.
- [ ] Composition and delegation — Q: Rebuild `class ElectricCar extends Car` so a car can switch engine type at runtime.
- [ ] Fragile base class — Q: A base class adds a method that calls an overridable one; what can break in subclasses?

Topic questions:

1. Model `Employee`, `Manager` and `Contractor` two ways (inheritance and composition) and argue which survives "a contractor becomes a manager".
2. When is inheritance still the right call? Give a concrete case.
3. Why do most LLD interviewers push you toward interfaces plus composition?

### 1.3 Polymorphism and abstraction

- [ ] Interfaces vs abstract classes — Q: Payment methods share validation logic; interface, abstract class, or both?
- [ ] Runtime polymorphism (overriding) — Q: Replace a `switch(vehicleType)` fee calculator with polymorphism.
- [ ] Compile-time polymorphism (overloading, generics) — Q: Write a generic `Repository<T, ID>` and say what it buys you.

Topic questions:

1. Remove every `dynamic_cast` from a notification sender that supports email, SMS and push.
2. What does "program to an interface, not an implementation" change in a parking-lot design?
3. Design a `Shape` hierarchy where adding a new shape needs zero edits to existing classes.

### 1.4 Relationships between classes

- [ ] Association, aggregation, composition — Q: `Library`–`Book`, `Order`–`OrderItem`, `Team`–`Player`: which relationship is each, and why?
- [ ] Multiplicity and ownership — Q: Who owns a `Seat` in a booking system: the `Show`, the `Screen`, or the `Booking`?
- [ ] Dependency and coupling — Q: A class creates its own `new MySQLClient()`; what is wrong and how do you fix it?

Topic questions:

1. Draw the relationships for Hotel → Room → Booking → Guest → Payment, with multiplicities.
2. How do relationship choices change what happens when you delete a parent object?
3. Spot the circular dependency in `User ↔ Order ↔ Cart` and break it.

### 1.5 Enums, exceptions and generics in design

- [ ] Enums with behaviour — Q: Make `VehicleType` carry its own parking rate instead of a lookup table.
- [ ] Custom exceptions and error contracts — Q: Design the error types for a `withdraw()` call: which are exceptions, which are return values (e.g. std::optional or std::expected), and why?
- [ ] Generics and bounded types — Q: Write `Cache<K, V>` whose eviction policy is pluggable.

Topic questions:

1. When should a status be an enum, and when should it be a State object (Phase 4)?
2. How do you report "seat already booked" so the caller can recover?
3. Where do generics reduce duplicated code in a typical LLD answer?

## Phase 2 — SOLID and design principles (Basic, \~4 days)

Goal: spot a violation in someone else's code within a minute and fix it with a small, named refactor. Interviewers ask "which principle does this break?" far more often than "define SOLID".

### 2.1 Single Responsibility (SRP)

- [ ] Reasons to change — Q: `InvoiceService` calculates totals, renders a PDF and emails it; split it and name each class.
- [ ] Cohesion — Q: How do you tell a cohesive class from a "god class" just by reading its method names?
- [ ] SRP at method level — Q: Break a 120-line `bookTicket()` into steps without changing behaviour.

Topic questions:

1. Find the SRP violations in a `UserController` that validates input, hashes passwords, writes to the DB and sends a welcome email.
2. Can SRP be over-applied? Show what too many tiny classes costs.
3. Apply SRP to one service from your own SupplyNote work and explain the split.

### 2.2 Open/Closed (OCP)

- [ ] Extension through interfaces — Q: Add a "festive discount" to a pricing engine without editing existing discount classes.
- [ ] Plugin and registry patterns — Q: Register new report exporters (CSV, Excel, Parquet) at startup with no `if/else` chain.
- [ ] Where OCP stops — Q: Which part of the code is allowed to change when a new type is added, and why is one factory edit acceptable?

Topic questions:

1. Make a parking-lot fee calculator open for new vehicle types and new pricing rules.
2. Refactor `NotificationService.send(type, msg)` with a switch into an OCP-compliant design.
3. How does OCP show up in a machine coding round when the interviewer adds a requirement at minute 60?

### 2.3 Liskov Substitution (LSP)

- [ ] Behavioural contracts — Q: `ReadOnlyFile extends File` throws on `write()`; why does that break LSP?
- [ ] Pre- and post-conditions — Q: A subclass of `PaymentProcessor` accepts fewer currencies; is that allowed?
- [ ] Fixing hierarchies — Q: Redesign the `Bird`/`Penguin`/`fly()` hierarchy so it holds.

Topic questions:

1. Give an LSP violation from a vehicle or account hierarchy and fix it two ways.
2. How does LSP justify splitting interfaces (ISP) or preferring composition?
3. What test would catch an LSP violation automatically?

### 2.4 Interface Segregation (ISP)

- [ ] Fat interfaces — Q: `Machine` has `print()`, `scan()` and `fax()`; a basic printer must implement all three. Fix it.
- [ ] Role interfaces — Q: Split `UserRepository` for a service that only reads users.
- [ ] Client-specific contracts — Q: Design the interfaces a delivery partner app and an admin dashboard need from one `Order` model.

Topic questions:

1. Break a 15-method `StorageService` into role interfaces and show who depends on which.
2. How does ISP make mocking easier in tests?
3. When does splitting interfaces go too far?

### 2.5 Dependency Inversion (DIP)

- [ ] Depend on abstractions — Q: `OrderService` imports `RazorpayClient` directly; invert the dependency.
- [ ] Dependency injection (constructor, setter, container) — Q: Wire `OrderService`, `PaymentGateway` and `Notifier` with constructor injection and no framework.
- [ ] Ports and adapters — Q: Where does the interface live: next to the service or next to the database code?

Topic questions:

1. Make a rate limiter swappable between in-memory and Redis without touching callers.
2. DIP vs DI vs IoC: explain the difference in two sentences each.
3. Show how DIP lets you test `CheckoutService` without a network call.

### 2.6 Supporting principles

- [ ] DRY vs accidental duplication — Q: Two validators look identical today; should you merge them?
- [ ] KISS and YAGNI — Q: The interviewer did not ask for multi-currency; do you design for it?
- [ ] Composition over inheritance — Q: Model game characters with abilities (fly, swim, shoot) without a class explosion.
- [ ] Law of Demeter — Q: Rewrite `order.getCustomer().getAddress().getCity()` and explain the benefit.
- [ ] Fail fast and defensive design — Q: Where do you validate input in a three-layer design, and where do you not?

Topic questions:

1. Review a 50-line snippet and name every principle it breaks, ordered by impact.
2. Which principle would you trade away under a 90-minute machine coding clock, and why?
3. Explain coupling and cohesion with one example of each from a payments system.

## Phase 3 — Modelling: from requirements to a class diagram (Basic → Intermediate, \~4 days)

Goal: turn a one-line prompt into a clear scope and a class diagram in 15 minutes. Most rejected LLD rounds go wrong here, before any pattern or code.

### 3.1 Requirement gathering

- [ ] Functional vs non-functional — Q: For "design BookMyShow", list five functional and three non-functional requirements in two minutes.
- [ ] Actors and use cases — Q: Who are the actors in a food-delivery app, and what does each one do?
- [ ] Scoping out loud — Q: Write the "out of scope" list for a Splitwise design, and say why each item is out.

Topic questions:

1. Run a 5-minute mock clarification for "design a vending machine" and record every question you would ask.
2. Which clarifying questions change the design, and which are filler?
3. How do you recover when you realise mid-design that you misunderstood a requirement?

### 3.2 Finding entities and responsibilities

- [ ] Noun–verb analysis — Q: Extract candidate classes and methods from a 6-line library-management prompt.
- [ ] CRC cards (class, responsibility, collaborators) — Q: Write CRC cards for `ParkingLot`, `Floor`, `Spot` and `Ticket`.
- [ ] Rich vs anemic domain model — Q: Should `Booking.cancel()` hold the refund rules, or should `BookingService`?

Topic questions:

1. Model an elevator system's entities and say which one owns the scheduling decision.
2. Where do you draw the line between a model class and a service class?
3. Which entities need an identity (ID), and which are plain values?

### 3.3 UML class diagrams

- [ ] Notation: visibility, attributes, methods — Q: Draw `Account` with private balance, a public `deposit()` and a protected `audit()`.
- [ ] Relationship arrows and multiplicity — Q: Draw `Order 1—* OrderItem *—1 Product` with the right arrows.
- [ ] Interfaces and realization — Q: Show `PaymentStrategy` with `UpiPayment` and `CardPayment` implementing it.

Topic questions:

1. Draw the full class diagram for a parking lot in 10 minutes, on paper or in Excalidraw.
2. What level of detail does an interviewer actually want in the diagram?
3. Turn your diagram into C++ abstract classes (pure virtual interfaces) without changing any names.

### 3.4 Sequence and state diagrams

- [ ] Sequence diagrams — Q: Draw the "book a seat" flow across `Client`, `BookingService`, `SeatLock`, `PaymentService` and `NotificationService`.
- [ ] State machines — Q: Draw the states and transitions of an order: created, paid, shipped, delivered, cancelled, refunded.
- [ ] Failure paths — Q: Add the "payment fails after the seat is locked" branch to the booking sequence.

Topic questions:

1. Which flows deserve a sequence diagram in a 60-minute round, and which do not?
2. Model a ride's lifecycle as a state machine and list the illegal transitions.
3. Use a state diagram to find a missing requirement in a vending machine.

### 3.5 API and method signatures

- [ ] Designing public methods — Q: Write the public API of `RateLimiter` before writing any implementation.
- [ ] Inputs, outputs and errors — Q: What should `bookSeats(showId, seatIds, userId)` return on partial success?
- [ ] Naming — Q: Rename five vague methods (`process`, `handle`, `doWork`, `manage`, `execute`) in a sample design.

Topic questions:

1. Design the method signatures for a Splitwise `ExpenseService` covering equal, exact and percentage splits.
2. How do you keep an API stable when the interviewer adds a requirement later?
3. Where do DTOs end and domain models begin in an LLD answer?

## Phase 4 — Design patterns (Intermediate, \~8 days)

Goal: for each pattern, know the problem it solves, its class shape, one interview problem where it fits, and when it is overkill. Learn the **must-know** ones first; about eight patterns cover most interview problems: Strategy, Observer, State, Factory, Builder, Singleton, Decorator and Chain of Responsibility.

Priority key: **must-know** = appears in most LLD rounds; **good to know** = shows up in specific problems; **awareness** = be able to explain it.

### 4.1 Creational patterns

- [ ] Singleton (must-know) — Q: Make a thread-safe `ConfigManager` singleton, then explain why it hurts testability and what you would use instead.
- [ ] Factory Method / Simple Factory (must-know) — Q: Create the right `Vehicle` or `PaymentMethod` from a string without `if/else` in the caller.
- [ ] Abstract Factory (good to know) — Q: Build UI components for light and dark themes as matching families.
- [ ] Builder (must-know) — Q: Build an immutable `HttpRequest` or `Pizza` with many optional parts and validation in `build()`.
- [ ] Prototype (awareness) — Q: Clone a configured `Document` template cheaply; deep copy or shallow?
- [ ] Object Pool (awareness) — Q: Design a DB connection pool with a maximum size and a borrow timeout.

Topic questions:

1. In a parking lot, which creational patterns would you use and where exactly?
2. Factory vs Abstract Factory vs Builder: when do you pick each? Give one line per choice.
3. Is Singleton an anti-pattern? Argue both sides in under a minute.

### 4.2 Structural patterns

- [ ] Adapter (must-know) — Q: Wrap two payment gateways with different SDKs behind one `PaymentGateway` interface.
- [ ] Decorator (must-know) — Q: Add toppings to a coffee, or logging and retry to an HTTP client, without subclass explosion.
- [ ] Facade (good to know) — Q: Hide inventory, payment and shipping behind a single `placeOrder()`.
- [ ] Proxy (good to know) — Q: Add caching and access control in front of a slow `ReportService`.
- [ ] Composite (good to know) — Q: Model a file system where folders and files share `getSize()`.
- [ ] Bridge (awareness) — Q: Separate `Notification` types from delivery channels so they can vary independently.
- [ ] Flyweight (awareness) — Q: Render a million chess or map tiles while sharing their intrinsic state.

Topic questions:

1. Decorator vs Proxy vs Adapter: all three wrap an object, so how do you tell them apart?
2. Design a pricing pipeline where coupons, taxes and delivery fees stack in any order.
3. Which structural pattern would you use for a menu with nested sub-menus, and why?

### 4.3 Behavioural patterns

- [ ] Strategy (must-know) — Q: Swap parking fee rules, split types in Splitwise, or ride-matching algorithms at runtime.
- [ ] Observer / pub-sub (must-know) — Q: Notify users when a stock price crosses their alert, without the stock knowing who listens.
- [ ] State (must-know) — Q: Implement a vending machine whose behaviour changes in Idle, HasMoney, Dispensing and OutOfStock.
- [ ] Chain of Responsibility (must-know) — Q: Build an ATM cash dispenser (2000/500/100 notes) or a request validation pipeline.
- [ ] Command (good to know) — Q: Add undo/redo to a text editor or queue commands for a smart-home controller.
- [ ] Template Method (good to know) — Q: Share the steps of report generation while letting CSV and PDF differ.
- [ ] Iterator (good to know) — Q: Iterate a custom collection (e.g. a playlist with shuffle) without exposing its internals.
- [ ] Mediator (good to know) — Q: Coordinate aircraft through a control tower, or users in a chat room.
- [ ] Memento (awareness) — Q: Save and restore an editor's state without breaking encapsulation.
- [ ] Visitor (awareness) — Q: Add tax and export operations to a fixed set of product types without editing them.

Topic questions:

1. Strategy vs State: the class diagrams look the same, so what is the real difference?
2. Pick the patterns for an elevator system and justify each one in one sentence.
3. Design a notification system using Observer plus Strategy plus Factory, and show where each fits.

### 4.4 Using patterns well

- [ ] Pattern smell detection — Q: Which pattern removes a 200-line `switch` on order status?
- [ ] Combining patterns — Q: Show Factory creating Strategies that an Observer triggers, in one flow.
- [ ] When not to use a pattern — Q: When is a plain function better than Strategy?

Topic questions:

1. Explain your pattern choices to a sceptical interviewer who says "this is overengineered".
2. Retrofit a pattern into existing messy code without a big-bang rewrite.
3. Name three patterns you have already used at work, even if you did not call them by name.

## Phase 5 — Concurrency and thread safety (Intermediate → Advanced, \~6 days)

Goal: when the interviewer asks "what if two users do this at once?", name the race, pick a mechanism, and code it correctly. This is the most common SDE-2 follow-up. Practise these in C++ with std::thread, std::mutex, std::condition_variable and std::atomic, and also learn the distributed versions (Redis locks, DB row locks) that Node services rely on.

### 5.1 Core concepts

- [ ] Race conditions and critical sections — Q: Show how two threads calling `withdraw(100)` on a balance of 150 can both succeed.
- [ ] Atomicity, visibility and ordering — Q: Why can a thread loop forever on a non-volatile `running` flag?
- [ ] Deadlock, livelock and starvation — Q: Write two transfers (A→B and B→A) that deadlock, then fix them with lock ordering.

Topic questions:

1. Explain the difference between thread-safe and stateless, with an example of each.
2. Name the four conditions for deadlock and which one you usually break.
3. How does concurrency differ in a Node.js service, a Java service and a Go service?

### 5.2 Locking mechanisms

- [ ] Mutex / synchronized / ReentrantLock — Q: Make `SeatInventory.book()` thread-safe; lock the whole show or each seat?
- [ ] Read–write locks — Q: A cache has 95% reads; which lock do you use and why?
- [ ] Optimistic locking (version numbers, CAS) — Q: Implement `updateStock()` with a version check and a retry loop.
- [ ] Lock granularity — Q: Compare one global lock, per-floor locks and per-spot locks for a parking lot.

Topic questions:

1. Pessimistic vs optimistic locking: which suits ticket booking and which suits a wiki edit?
2. How do you avoid holding a lock during a slow network call (e.g. payment)?
3. Design "lock a seat for 10 minutes, release if unpaid" with an expiry.

### 5.3 Concurrent data structures and atomics

- [ ] Atomic counters — Q: Count requests per second across threads without a lock.
- [ ] Concurrent maps — Q: Why is `if (!map.has(k)) map.set(k, v)` unsafe, and what replaces it?
- [ ] Blocking queues — Q: Implement a bounded producer–consumer queue with wait and notify, or with channels.

Topic questions:

1. Build a thread-safe LRU cache and explain every lock you take.
2. When is a lock-free structure worth the complexity?
3. Design an in-memory pub-sub broker that many producers and consumers share.

### 5.4 Executors, async and scheduling

- [ ] Thread pools — Q: Size a pool for CPU-bound vs IO-bound work.
- [ ] Futures, promises and async/await — Q: Fan out three API calls, return when all finish, and time out after 2 seconds.
- [ ] Scheduled and delayed tasks — Q: Design a job scheduler that runs tasks at a given time with retries.

Topic questions:

1. Design a task scheduler with priorities and a fixed worker pool.
2. How do you cancel in-flight work cleanly?
3. What happens to queued tasks when the service shuts down?

### 5.5 Classic concurrency problems

- [ ] Producer–consumer — Q: Implement it with a bounded buffer and graceful shutdown.
- [ ] Readers–writers — Q: Prevent writer starvation in your solution.
- [ ] Rate limiter under concurrency — Q: Make a token bucket correct when 100 threads call `allow()` at once.
- [ ] Dining philosophers / print in order — Q: Solve LeetCode 1114 (Print in Order) and 1115 (Print FooBar Alternately).

Topic questions:

1. Which classic problem does "book the last seat" map to, and which does "order processing queue" map to?
2. Implement a thread-safe singleton three ways and rank them.
3. Explain how you would test concurrent code so a race actually shows up.

### 5.6 Beyond one process

- [ ] Distributed locks (Redis `SET NX PX`, Redlock caveats) — Q: Two app servers both try to book seat A7; how does the lock work across them?
- [ ] Database-level concurrency — Q: Use `SELECT … FOR UPDATE` vs a unique constraint to stop double booking.
- [ ] Idempotency keys — Q: A payment request is retried after a timeout; how do you avoid charging twice?

Topic questions:

1. Why is an in-memory lock not enough once you run three instances?
2. Design idempotent "place order" across retries and duplicate clicks.
3. Where do your Kafka consumers at work need idempotency, and how did you (or would you) get it?

## Phase 6 — Classic LLD problems (Advanced, \~12 days)

Goal: design and code each problem below, in order, using the answer framework from the first section. Mark a row **Designed** when you have the class diagram and patterns, **Coded** when it runs, and **Mastered** when you can redo it from scratch in 90 minutes and answer its twist. Do at least the first 18 before interviewing; rows 19–26 are what separates strong SDE-2 answers.

| Status | # | Problem | Level | Core patterns and concepts | Twist question to answer |
| --- | --- | --- | --- | --- | --- |
| Not started | 1 | Parking lot | Basic | Strategy (fees), Factory, Singleton, spot allocation | Add EV charging spots and switch from hourly to slab pricing without editing old classes. |
| Not started | 2 | Tic-tac-toe / Snake and ladder | Basic | Game loop, Strategy (win rule), State | Support an N×N board and K players with an O(1) win check per move. |
| Not started | 3 | Vending machine | Basic | State, enums with behaviour | A product runs out mid-transaction: refund correctly and return to a valid state. |
| Not started | 4 | Library management | Basic | Repository, Observer (reservations), fines | Add a waitlist that notifies the next member when a book is returned. |
| Not started | 5 | Logging framework | Basic | Chain of Responsibility (levels), Strategy (sinks), Singleton | Make logging async without losing message order or dropping logs on shutdown. |
| Not started | 6 | Stack Overflow / Q&A with voting | Basic | Observer, reputation rules, tags | Change reputation rules (e.g. downvote costs) without touching vote handling. |
| Not started | 7 | Splitwise | Intermediate | Strategy (equal / exact / percent), balance sheet | Simplify debts so a group settles in the fewest transactions. |
| Not started | 8 | BookMyShow / movie booking | Intermediate | Seat locking with expiry, Strategy (pricing), concurrency | Two users click the same seat at the same millisecond: who wins and how? |
| Not started | 9 | Rate limiter | Intermediate | Strategy (token bucket, sliding window), atomics | Enforce per-user and per-API limits at once, then move the counters to Redis. |
| Not started | 10 | LRU / LFU cache | Intermediate | HashMap + doubly linked list, Strategy (eviction), locking | Add per-key TTL and make it thread-safe without one global lock. |
| Not started | 11 | Elevator system | Intermediate | State, Strategy (scheduling), Observer | Dispatch requests across four elevators to minimise wait time. |
| Not started | 12 | In-memory file system | Intermediate | Composite, path parsing, permissions | Add `mv` and `find -name` with wildcards. |
| Not started | 13 | Hotel / meeting-room booking | Intermediate | Interval conflicts, concurrency, Strategy (room choice) | Support recurring meetings and suggest the nearest free slot. |
| Not started | 14 | Notification service | Intermediate | Observer, Strategy (channels), Template Method, retries | Respect user preferences and quiet hours, and cap each user at 5 messages an hour. |
| Not started | 15 | ATM | Intermediate | State, Chain of Responsibility (notes) | The account is debited but cash fails to dispense: how do you recover? |
| Not started | 16 | Shopping cart + inventory (Flipkart-style) | Intermediate | Reservation with expiry, Strategy (coupons), Observer | Reserve stock during checkout and release it if payment is abandoned. |
| Not started | 17 | Chess | Intermediate | Strategy per piece, Command (undo), validation | Add undo/redo and detect check and checkmate. |
| Not started | 18 | Cricbuzz-style live scores | Intermediate | Observer, State (innings), aggregates | Push score updates to a million subscribers without blocking the scorer. |
| Not started | 19 | Food delivery order flow (Swiggy / Zomato) | Advanced | State, Observer, Strategy (partner assignment) | Reassign the delivery partner if they do not accept within 30 seconds. |
| Not started | 20 | Ride hailing (Uber / Ola) | Advanced | Strategy (matching), State, Observer (location) | Add surge pricing and handle a driver accepting two rides at once. |
| Not started | 21 | Payments / wallet (PhonePe / Razorpay) | Advanced | Idempotency, State, Adapter (gateways), ledger | Handle a gateway timeout, then refunds and daily reconciliation. |
| Not started | 22 | Message queue / pub-sub (Kafka-lite) | Advanced | Observer, offsets, consumer groups, concurrency | Add consumer groups and replay from an offset. |
| Not started | 23 | Job scheduler / cron | Advanced | Priority queue, worker pool, Command, retries | Retry with exponential backoff and catch up on runs missed during downtime. |
| Not started | 24 | Key-value store with transactions | Advanced | Command, Memento, nested scopes | Support nested `BEGIN` / `ROLLBACK` / `COMMIT` in O(changes). |
| Not started | 25 | Stock exchange order matching | Advanced | Order book with priority queues, concurrency | Handle partial fills, cancellations and price-time priority. |
| Not started | 26 | Coupon / rule engine | Advanced | Composite, Chain of Responsibility, Interpreter | Combine rules with AND / OR and explain which rule applied to an order. |

For each problem, keep one page of notes: requirements, class diagram, patterns with a one-line reason each, the concurrency risk, and the twist answer. Rereading these pages is your revision the week before an interview.

## Phase 7 — The machine coding round (Advanced, \~6 days, overlaps Phase 6)

Goal: ship working, readable, extensible code in 90 minutes. Flipkart, Swiggy, Meesho, PhonePe, Razorpay and similar companies judge you mainly on whether it runs, how it is structured, and how fast you absorb a new requirement.

### 7.1 Project setup and structure

- [ ] A ready skeleton — Q: Can you create a C++ project (CMake or a single-file g++ build) with a runnable `main`, a tests folder and no build errors in under 3 minutes?
- [ ] Layering: models, services, repositories, strategies, exceptions — Q: Lay out folders for a Splitwise solution before writing any logic.
- [ ] In-memory repositories behind interfaces — Q: Write `InMemoryUserRepository implements UserRepository` so a DB could replace it later.

Topic questions:

1. What does your standard skeleton look like, and how long does it take you to type?
2. Where does input parsing live, and why never in a service?
3. How do you name packages so the interviewer understands your design from the folder tree alone?

### 7.2 Time management in the round

- [ ] The 90-minute budget — Q: Write down your split: requirements, models, core logic, driver, extras.
- [ ] Must-have first — Q: Given eight requirements, which three do you build first and why?
- [ ] Always runnable — Q: How do you keep the code compiling and demoable every 15 minutes?

Topic questions:

1. Practise a full 90-minute timed run on BookMyShow and log where the time went.
2. You are at minute 70 with two features left; what do you do?
3. How do you show unfinished work so it still earns credit?

### 7.3 Code quality signals reviewers check

- [ ] Naming and small methods — Q: Rewrite a 60-line method into steps that read like the requirement.
- [ ] Validation and custom errors — Q: Which invalid inputs must your Splitwise code reject, and with which errors?
- [ ] No hard-coding — Q: Move magic numbers (rates, limits, timeouts) into config or constructor parameters.

Topic questions:

1. Review your own Phase 6 code against a checklist of ten quality signals.
2. What do interviewers mean by "extensible", concretely?
3. Which shortcuts are acceptable in machine coding, and which cost you the round?

### 7.4 Handling the live twist

- [ ] Extending without rewriting — Q: At minute 60 the interviewer adds "percentage split"; show the diff you would make.
- [ ] Explaining trade-offs — Q: Justify an in-memory map over a list for lookups in one sentence.
- [ ] Demo and tests — Q: Write a driver that runs five scenarios, including two failures, and prints readable output.

Topic questions:

1. Practise three twists per Phase 6 problem with a friend or a timer.
2. How do you answer "how would this work with a real database?" in two minutes?
3. What do you say when you notice a bug in your own code mid-demo?

### Machine coding checklist (run it at minute 85)

- [ ] Code compiles and the driver runs every main flow
- [ ] Models, services and repositories are separated
- [ ] Every extension point named in the requirements sits behind an interface
- [ ] Inputs are validated and errors are specific
- [ ] No business logic in `main` or in models that should not own it
- [ ] Concurrency risk named, and handled where cheap
- [ ] One or two unit tests for the trickiest rule

## Phase 8 — Expert level: what gets probed after your design works (\~6 days)

Goal: handle the last 15 minutes of a strong round, when the interviewer stops checking whether your design works and starts checking whether it would survive production. This is where your real backend experience (Kafka, ClickHouse, a 30-finding pentest) becomes an advantage; tie answers back to it.

### 8.1 Extensibility and change

- [ ] Plugin points and registries — Q: Add a new payment method to your design by adding one class and one registration line.
- [ ] Configuration over code — Q: Which of your parking-lot rules should live in config, and which in code?
- [ ] Backward-compatible changes — Q: Add a field to `Order` without breaking existing consumers of its events.

Topic questions:

1. Take any Phase 6 design and list the three most likely future requirements; show each one's diff.
2. How do you keep a design extensible without speculative generality (YAGNI)?
3. Where would feature flags sit in your class diagram?

### 8.2 Domain modelling depth

- [ ] Aggregates and consistency boundaries — Q: In a booking system, what must change atomically together, and what can be eventually consistent?
- [ ] Domain events — Q: Model `OrderPlaced` and `PaymentCaptured` as events, and decide who publishes and who reacts.
- [ ] Money, time and IDs — Q: Why should money never be a float, and how do you handle time zones in a booking?

Topic questions:

1. Draw the aggregate boundaries for a food-delivery order and explain each one.
2. When is an event-driven design better than direct service calls inside one process?
3. Model a ledger (double-entry) for a wallet and show why it makes refunds safe.

### 8.3 Persistence and the LLD–HLD boundary

- [ ] Repository pattern with a real store — Q: Swap your in-memory repository for PostgreSQL; which interfaces change?
- [ ] Transactions and consistency — Q: Where does the transaction boundary sit in `placeOrder()`?
- [ ] Caching layers — Q: Add a cache to the seat-map read path and say how you keep it correct.

Topic questions:

1. Turn your BookMyShow LLD into a sketch of the tables and indexes it needs.
2. What would you move to a queue (Kafka) and what must stay synchronous?
3. Where does LLD end and HLD begin in an answer, and how do you signal that you know the difference?

### 8.4 Failure handling and resilience

- [ ] Retries, backoff and idempotency — Q: Make the notification sender retry safely without duplicate messages.
- [ ] Timeouts and circuit breakers — Q: Wrap the payment gateway adapter with a circuit breaker; where does it live in the class diagram?
- [ ] Compensation (saga-style) — Q: The hotel is booked but the flight fails; how does your design undo the hotel?

Topic questions:

1. List every failure point in your ride-hailing design and its handling.
2. How do you design for partial failure in a multi-step checkout?
3. What do you log, and what metrics do you emit, for the rate limiter?

### 8.5 Testability and testing

- [ ] Dependency injection for tests — Q: Unit test `BookingService` with fake repositories and a fake clock.
- [ ] Testing time and randomness — Q: How do you test seat-lock expiry without waiting ten minutes?
- [ ] Contract and concurrency tests — Q: Write a test that fires 100 concurrent bookings at one seat and asserts exactly one succeeds.

Topic questions:

1. Which three tests would you write first for Splitwise, and why those?
2. How do design choices (static calls, singletons, `new` everywhere) make testing hard?
3. Explain test doubles: stub, mock, fake, spy. Which do you reach for most?

### 8.6 Security and correctness by design

- [ ] Authorization in the model — Q: Where does "only the group admin can delete an expense" get enforced?
- [ ] Input trust boundaries — Q: Which fields in a booking request must the server recompute instead of trusting?
- [ ] Auditability — Q: Add an audit trail to wallet transactions without cluttering business logic.

Topic questions:

1. Use your SupplyNote pentest experience to point out two security flaws in a sample LLD.
2. How do you prevent price tampering in a cart design?
3. Where does rate limiting belong in a layered design?

### 8.7 Communicating like a senior engineer

- [ ] Trade-off statements — Q: Phrase a design decision as "I chose X over Y because Z; it costs W".
- [ ] Driving the interview — Q: Practise asking "would you like me to go deeper on concurrency or extensibility?" at the right moment.
- [ ] Handling pushback — Q: The interviewer says your Strategy pattern is overkill; how do you respond without getting defensive?

Topic questions:

1. Record yourself explaining one design in 5 minutes and review it for filler and vagueness.
2. What do you do when you do not know the answer to a follow-up?
3. How do you summarise your design in the last 2 minutes?

## Company-wise trends

Use this to choose which Phase 6 problems to redo before each interview. It is approximate: it comes from commonly reported interview experiences up to 2026, not from official sources, and formats change. Check the company's latest LeetCode Discuss or GeeksforGeeks posts the week before.

| Company | LLD format usually reported | Problems often reported | What they weigh most |
| --- | --- | --- | --- |
| Flipkart | Machine coding, about 90 minutes, then a review discussion | Splitwise, parking lot, cab booking, inventory and cart, rate limiter | Runnable code, modularity, live extension |
| Swiggy | Machine coding plus an LLD discussion | Food delivery order flow, delivery assignment, rate limiter, cache | Real-domain modelling, concurrency |
| Meesho | Machine coding | Inventory, cart and order, coupon engine, Splitwise-like problems | Clean code, extension, edge cases |
| PhonePe | Machine coding, often long and strict | Wallet or payment flows, pub-sub queue, job scheduler, cache | Correctness, concurrency, tests |
| Razorpay | Machine coding or LLD discussion | Payment gateway or ledger, rate limiter, notification service | Idempotency, failure handling |
| CRED | Machine coding | Rewards or coupon engine, rule engine, parking lot | Extensibility, code quality |
| Uber | LLD or code-extension round | Ride matching, rate limiter, cache, elevator | Trade-offs, concurrency, testing |
| Amazon (SDE-2) | 45–60 min LLD discussion with partial code | Parking lot, locker system, library, file search (find command) | Object model, extensibility, Leadership Principles stories alongside |
| Atlassian | Code design / extend-existing-code round | Rate limiter, snake game, tag or ranking systems, middleware | Readability, testing, incremental change |
| Microsoft | LLD inside a design or coding round | Elevator, chess, cache, notification | OOP clarity, communication |
| Walmart Global Tech | LLD discussion | Inventory, parking lot, booking systems | Patterns, SOLID |
| Zepto, Groww, Series B–D startups | Short LLD inside a design or coding round | Their own domain (orders, portfolios, payments) | Entities, APIs, one tricky flow |

Rule of thumb: Indian product companies lean on machine coding (Phase 7); big-tech MNCs lean on discussion plus partial code (Phases 3–4 and 8). Practise both formats.

## 6-week plan and definition of done

At about 1 hour a day alongside DSA and applications, the full roadmap takes 6 weeks; each gate is a self-check before moving on. Start interviewing after Gate 2 rather than waiting for the end: real rounds are practice too.

&#91;embedded content: 6-week LLD plan · 6 blocks, 3 gates\]

If an interview is scheduled sooner, jump straight to that company's row in the trends table and redo its problems from Phase 6.

### You are done when

- [ ] You can answer every subtopic question in Phases 1–5 out loud without notes
- [ ] All eight must-know patterns are coded from memory in C++ (optionally Java too)
- [ ] At least 18 problems in the Phase 6 table are Mastered, including 7, 8, 9, 10 and 16
- [ ] You have finished two timed 90-minute machine coding runs with working code and the checklist passed
- [ ] You can answer one concurrency and one extensibility follow-up on any of your designs
- [ ] You have done two mock interviews and fixed what they exposed
