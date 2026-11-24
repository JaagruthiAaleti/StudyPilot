"""
Mock datasets and dynamic fallback generators for StudyPilot backend.
Provides end-to-end functionality when Gemini API key is not configured or offline.
"""

MOCK_STUDY_DATASETS = {
    "operating systems — paging": {
        "topic": "Operating Systems — Paging",
        "difficulty": "Intermediate",
        "mode": "Learn",
        "overview": "Paging is a memory management scheme by which an operating system stores and retrieves data from secondary storage for use in main memory. In a paging scheme, the operating system retrieves data from secondary storage in same-size blocks called pages. Paging permits the physical address space of a process to be non-contiguous.",
        "keyConcepts": [
            {
                "title": "PAGE",
                "description": "A fixed-size block of logical memory allocated to a process in virtual memory."
            },
            {
                "title": "FRAME",
                "description": "A fixed-size block of physical memory (RAM) matching the exact size of a page."
            },
            {
                "title": "PAGE TABLE",
                "description": "A data structure maintained by the OS kernel that maps virtual pages to physical frames."
            },
            {
                "title": "MMU (Memory Management Unit)",
                "description": "Hardware component that translates virtual memory addresses to physical RAM addresses using page tables."
            },
            {
                "title": "PAGE FAULT",
                "description": "An interrupt raised by hardware when a program accesses a page that is mapped in address space but not loaded in RAM."
            }
        ],
        "realWorldExample": "Imagine a university library where every book is split into identical 10-page booklets (Pages). The library shelves are organized into identical 10-page slots (Frames). Instead of keeping an entire heavy book in one place, the librarian keeps a Index Notebook (Page Table) tracking which shelf slot holds each booklet.",
        "commonMistakes": [
            "Confusing Pages (logical memory) with Frames (physical RAM memory).",
            "Assuming page sizes can vary dynamically within the same system architecture.",
            "Forgetting that internal fragmentation can occur on the last allocated page of a process.",
            "Thinking page tables reside in CPU cache instead of main memory RAM (except TLB cache)."
        ],
        "rememberThis": "💡 REMEMBER: Pages belong to Virtual Memory, Frames belong to Physical RAM, and Page Tables bridge the gap!",
        "quickRevision": [
            "Logical address is divided into Page Number (p) and Page Offset (d).",
            "Page Size is always a power of 2 (e.g., 4 KB = 4096 bytes).",
            "Paging eliminates External Fragmentation completely, but can cause Internal Fragmentation.",
            "TLB (Translation Lookaside Buffer) is a fast hardware cache used to speed up page table lookups.",
            "Page Fault triggers a disk fetch operation to load the missing page into a free frame."
        ],
        "practiceQuestions": [
            {
                "question": "What is the key difference between a Page and a Frame?",
                "answer": "A Page is a fixed-size chunk of logical/virtual memory space, whereas a Frame is a fixed-size chunk of physical RAM space. Both have identical byte sizes."
            },
            {
                "question": "Why does paging eliminate external fragmentation?",
                "answer": "Because any physical frame can be allocated to any process's page. Contiguous physical memory allocation is no longer required."
            },
            {
                "question": "What happens when a CPU generates a virtual address?",
                "answer": "The MMU splits the address into a page number (p) and offset (d). It looks up page 'p' in the page table to get frame 'f', then constructs the physical address as (f + d)."
            },
            {
                "question": "What is internal fragmentation in paging?",
                "answer": "If a process requests memory that is not an exact multiple of the page size, the last allocated page won't be fully occupied, wasting the remaining bytes inside that frame."
            }
        ]
    },
    "data structures — arrays": {
        "topic": "Data Structures — Arrays",
        "difficulty": "Beginner",
        "mode": "Learn",
        "overview": "An array is a linear data structure that collects elements of the same data type stored in contiguous memory locations. Each element can be accessed directly using an integer index starting from zero.",
        "keyConcepts": [
            {
                "title": "INDEX",
                "description": "A numeric offset representing an element's position relative to the starting memory address."
            },
            {
                "title": "CONTIGUOUS MEMORY",
                "description": "Elements are stored right next to each other in RAM with no gaps between byte boundaries."
            },
            {
                "title": "RANDOM ACCESS",
                "description": "Ability to access any element in constant time O(1) using pointer arithmetic: Base + (Index * ElementSize)."
            },
            {
                "title": "BOUNDS",
                "description": "The fixed capacity allocated to the array upon initialization in static arrays."
            }
        ],
        "realWorldExample": "Think of an egg carton with numbered slots from 0 to 11. Each slot holds one egg of identical size. Knowing the slot number allows you to immediately grab the exact egg without inspecting preceding slots.",
        "commonMistakes": [
            "Accessing an out-of-bounds index resulting in IndexOutOfBoundsException or segmentation fault.",
            "Confusing array size (allocated capacity) with array length (number of stored items).",
            "Assuming insertion at arbitrary positions is fast; shifting elements takes O(n) time."
        ],
        "rememberThis": "💡 REMEMBER: Arrays offer lightning-fast O(1) reads, but slow O(n) insertions and deletions!",
        "quickRevision": [
            "Access time: O(1) constant time.",
            "Search time: O(n) unsorted, O(log n) binary search on sorted arrays.",
            "Insertion / Deletion time: O(n) due to element shifting.",
            "Memory overhead: Very low since no pointers are needed per element.",
            "Static vs Dynamic: Static arrays have fixed sizes; dynamic arrays resize by doubling capacity."
        ],
        "practiceQuestions": [
            {
                "question": "Why is random access in an array O(1)?",
                "answer": "Because the exact memory location is calculated instantly via formula: Address = BaseAddress + (Index * SizeOfElement)."
            },
            {
                "question": "What is the main drawback of static arrays?",
                "answer": "Their size must be specified at creation time and cannot grow or shrink dynamically."
            }
        ]
    },
    "dbms — normalization": {
        "topic": "DBMS — Normalization",
        "difficulty": "Intermediate",
        "mode": "Learn",
        "overview": "Database normalization is the process of organizing data in a relational database to reduce redundancy and improve data integrity. It involves dividing large tables into smaller tables and defining relationships between them using normal forms (1NF, 2NF, 3NF, BCNF).",
        "keyConcepts": [
            {
                "title": "1NF (First Normal Form)",
                "description": "Ensures attributes are atomic (indivisible) and every record is unique."
            },
            {
                "title": "2NF (Second Normal Form)",
                "description": "Must be in 1NF and eliminate partial functional dependencies (all non-key attributes depend on whole primary key)."
            },
            {
                "title": "3NF (Third Normal Form)",
                "description": "Must be in 2NF and eliminate transitive functional dependencies (no non-key attribute depends on another non-key attribute)."
            },
            {
                "title": "BCNF (Boyce-Codd Normal Form)",
                "description": "A stricter version of 3NF where for every functional dependency X -> Y, X must be a super key."
            }
        ],
        "realWorldExample": "Imagine a spreadsheet recording student course enrollments where student names, addresses, and professor names are repeated on every row. Normalization splits this into three clean tables: Students, Courses, and Enrollments linked by IDs.",
        "commonMistakes": [
            "Over-normalizing databases which causes excessive JOIN queries and degraded read performance.",
            "Forgetting to satisfy lower normal forms before attempting higher normal forms.",
            "Confusing partial dependency (part of composite key) with transitive dependency (non-key attribute)."
        ],
        "rememberThis": "💡 REMEMBER: Every non-key column must depend on the key (1NF), the whole key (2NF), and nothing but the key (3NF) — so help me Codd!",
        "quickRevision": [
            "1NF eliminates repeating groups and multi-valued attributes.",
            "2NF eliminates partial dependencies on composite keys.",
            "3NF eliminates transitive dependencies between non-key fields.",
            "BCNF handles multiple overlapping candidate keys.",
            "Denormalization is intentionally done in data warehouses to speed up read queries."
        ],
        "practiceQuestions": [
            {
                "question": "What is atomic data in 1NF?",
                "answer": "Data values that cannot be divided further, such as storing single phone numbers instead of comma-separated lists in one column."
            },
            {
                "question": "What is a transitive dependency?",
                "answer": "When non-key column A determines non-key column B (A -> B), violating 3NF."
            }
        ]
    },
    "python — oop": {
        "topic": "Python — OOP",
        "difficulty": "Intermediate",
        "mode": "Learn",
        "overview": "Object-Oriented Programming (OOP) in Python is a programming paradigm that structures software design around data objects rather than functions and logic. It leverages key principles: Encapsulation, Abstraction, Inheritance, and Polymorphism.",
        "keyConcepts": [
            {
                "title": "CLASS & INSTANCE ATTRIBUTES",
                "description": "Class attributes are shared across all instances; instance attributes (defined in __init__) are unique per object."
            },
            {
                "title": "INHERITANCE & MRO",
                "description": "Subclasses inherit parent methods. Python uses C3 Linearization to calculate Method Resolution Order."
            },
            {
                "title": "ENCAPSULATION & NAME MANGLING",
                "description": "Double underscores (__attr) trigger name mangling to _ClassName__attr to prevent subclass collisions."
            },
            {
                "title": "DUNDER METHODS",
                "description": "Special double-underscore methods (__add__, __eq__, __str__) that enable operator overloading and built-in hooks."
            }
        ],
        "realWorldExample": "Think of a Blueprint (Class) for a car. Each manufactured vehicle (Instance) has its own color and VIN (Instance Attributes), but shares the engine design and horn sound (Class Attributes).",
        "commonMistakes": [
            "Modifying a mutable class attribute (like a list) assuming it will only affect one instance.",
            "Confusing Python's name mangling with true private memory isolation.",
            "Forgetting to call super().__init__() in derived class constructors."
        ],
        "rememberThis": "💡 REMEMBER: Classes are blueprints; Instances are built objects with shadow attributes!",
        "quickRevision": [
            "__init__ is the instance constructor.",
            "self refers to the bound instance object.",
            "super() accesses parent class methods.",
            "C3 Linearization resolves multiple inheritance order.",
            "@property defines managed getter/setter methods."
        ],
        "practiceQuestions": [
            {
                "question": "Why does changing a class attribute on an instance (e.g., c1.count = 10) not change Counter.count?",
                "answer": "Assigning to c1.count creates a new instance attribute on c1 that shadows the class attribute without mutating Counter.count."
            },
            {
                "question": "How does C3 Linearization prevent ambiguity in multiple inheritance?",
                "answer": "It builds a deterministic search order (MRO) that respects parent order and guarantees class monotonicity."
            }
        ]
    },
    "machine learning — linear regression": {
        "topic": "Machine Learning — Linear Regression",
        "difficulty": "Intermediate",
        "mode": "Learn",
        "overview": "Linear Regression is a fundamental supervised learning algorithm that models the linear relationship between continuous target variables and continuous/discrete predictor features by fitting a linear equation y = wX + b.",
        "keyConcepts": [
            {
                "title": "ORDINARY LEAST SQUARES (OLS)",
                "description": "Minimizes Mean Squared Error (MSE) loss function to calculate optimal slope weights and intercept."
            },
            {
                "title": "REGULARIZATION (L1 & L2)",
                "description": "L1 (Lasso) zero-out non-essential weights; L2 (Ridge) smoothly shrinks weights to prevent overfitting."
            },
            {
                "title": "HOMOSCEDASTICITY",
                "description": "Assumption that error terms (residuals) maintain constant variance across all feature values."
            },
            {
                "title": "ADJUSTED R-SQUARED",
                "description": "Evaluation metric that penalizes adding features that do not statistically improve predictive power."
            }
        ],
        "realWorldExample": "Estimating real estate house prices based on square footage. The base line sets a baseline price per square foot, adjusted by additional features like bedroom counts.",
        "commonMistakes": [
            "Using standard R-squared to evaluate models with dozens of uninformative features.",
            "Failing to standardize features before running Gradient Descent optimization.",
            "Ignoring residual plots showing non-constant variance (heteroscedasticity)."
        ],
        "rememberThis": "💡 REMEMBER: Minimize MSE, standardize features for gradient descent, and monitor Adjusted R^2!",
        "quickRevision": [
            "Loss function: Mean Squared Error (MSE).",
            "L1 Lasso = Feature selection; L2 Ridge = Multicollinearity reduction.",
            "Unscaled features distort gradient descent loss contours into steep ellipses.",
            "Funnel-shaped residual plots indicate heteroscedasticity violations.",
            "Standard R^2 never decreases when adding features; Adjusted R^2 penalizes noise."
        ],
        "practiceQuestions": [
            {
                "question": "Why is Mean Squared Error preferred over Sum of Absolute Errors in OLS?",
                "answer": "MSE is continuously differentiable and penalizes larger errors more heavily via squaring."
            },
            {
                "question": "What happens when random noise features are added to Linear Regression?",
                "answer": "Standard R^2 remains unchanged or increases, while Adjusted R^2 decreases due to the feature count penalty."
            }
        ]
    }
}

MOCK_QUIZ_DATASETS = {
    "operating systems — paging": {
        "topic": "Operating Systems — Paging",
        "questions": [
            {
                "id": 1,
                "question": "A process requires 18 KB of memory and the system page size is 4 KB. How many pages must the operating system allocate for this process, and how much internal fragmentation occurs in the final page?",
                "options": [
                    "4 pages allocated; 2 KB of internal fragmentation in the last page",
                    "5 pages allocated; 2 KB of internal fragmentation in the last page",
                    "5 pages allocated; 0 KB of internal fragmentation",
                    "4 pages allocated; 0 KB of internal fragmentation (external fragmentation occurs)"
                ],
                "correctAnswer": 1,
                "explanation": "18 KB / 4 KB = 4 full pages (16 KB) + 2 KB remaining. Because memory is allocated in full 4 KB blocks, a 5th page is required. The unused 2 KB in that 5th page causes 2 KB of internal fragmentation."
            },
            {
                "id": 2,
                "question": "System A uses 4 KB pages while System B uses 2 MB superpages. Both systems have 4 GB of physical RAM. Which trade-off correctly describes System B compared to System A?",
                "options": [
                    "System B has a larger page table and higher TLB miss rate",
                    "System B reduces page-table memory overhead and increases TLB hit rates, but increases potential internal fragmentation",
                    "System B eliminates internal fragmentation completely while increasing page table size",
                    "System B requires more bits for the page offset in address translation, increasing virtual address length"
                ],
                "correctAnswer": 1,
                "explanation": "Larger page sizes (2 MB vs 4 KB) mean far fewer total pages, drastically reducing page table memory footprint and TLB misses. However, small process allocations in a 2 MB frame waste more unused memory space (internal fragmentation)."
            },
            {
                "id": 3,
                "question": "A 32-bit system uses single-level paging with a 4 KB page size. If each page table entry (PTE) takes 4 bytes, what is the size of the full page table for a process?",
                "options": [
                    "4 KB",
                    "1 MB",
                    "4 MB",
                    "16 MB"
                ],
                "correctAnswer": 2,
                "explanation": "4 KB page size = 2^12 bytes, leaving 32 - 12 = 20 bits for the page number. 2^20 entries = 1,048,576 pages. At 4 bytes per entry, total size = 1,048,576 * 4 bytes = 4,194,304 bytes = 4 MB per process."
            },
            {
                "id": 4,
                "question": "During address translation for virtual address 0x00045120, the MMU encounters a TLB miss. What sequence of steps occurs next?",
                "options": [
                    "The OS immediately terminates the process with an unhandled page fault exception",
                    "The MMU queries the page table in RAM; if present bit is 1, it updates TLB and translates physical address; if 0, it triggers a page fault trap",
                    "The CPU allocates a free frame from disk without consulting the page table",
                    "The process is suspended until secondary disk memory is reindexed"
                ],
                "correctAnswer": 1,
                "explanation": "On a TLB miss, hardware accesses the page table in main memory. If the page is present in RAM, TLB is updated and translation completes. If absent (present bit 0), a page fault trap triggers the OS to fetch the page from swap disk."
            },
            {
                "id": 5,
                "question": "Two distinct processes P1 and P2 have virtual page 5 of P1 and virtual page 12 of P2 mapped to physical frame F8. Which statement is correct?",
                "options": [
                    "This is invalid because a physical frame can only be referenced by one virtual address space",
                    "P1 and P2 can share physical RAM memory, enabling fast zero-copy inter-process communication (IPC)",
                    "Both processes must use identical virtual page numbers to access shared physical frames",
                    "Modifying data via P1 will invalidate frame F8 and force P2 to trigger a page fault"
                ],
                "correctAnswer": 1,
                "explanation": "Shared memory permits different virtual page numbers across distinct processes to map to the exact same physical frame in RAM. This allows zero-copy inter-process communication."
            }
        ]
    },
    "data structures — arrays": {
        "topic": "Data Structures — Arrays",
        "questions": [
            {
                "id": 1,
                "question": "An array of 64-bit integers starts at base RAM address 0x1000. Using 0-based indexing, at what memory address is the element at index 5 stored?",
                "options": [
                    "0x1005",
                    "0x1020",
                    "0x1028",
                    "0x1040"
                ],
                "correctAnswer": 2,
                "explanation": "Address = BaseAddress + (Index * ElementSize). Each 64-bit integer is 8 bytes. Offset = 5 * 8 = 40 bytes = 0x28 in hexadecimal. Base 0x1000 + 0x28 = 0x1028."
            },
            {
                "id": 2,
                "question": "You are building an event logging service that constantly appends incoming logs to the end of a list and frequently reads logs by random historical index. Which data structure offers optimal time complexity?",
                "options": [
                    "Static array with fixed capacity",
                    "Singly Linked List",
                    "Dynamic Array (e.g. Python list / C++ std::vector), providing amortized O(1) appends and O(1) random index access",
                    "Sorted Array"
                ],
                "correctAnswer": 2,
                "explanation": "Dynamic arrays provide O(1) constant-time direct index access via pointer arithmetic and amortized O(1) append operations when expanding capacity."
            },
            {
                "id": 3,
                "question": "Consider an unsorted array `arr = [4, 1, 7, 3, 9]`. If you swap elements in-place to reverse the array using two pointers (`left` and `right`), how many swap operations are executed?",
                "options": [
                    "2 swaps",
                    "4 swaps",
                    "5 swaps",
                    "1 swap"
                ],
                "correctAnswer": 0,
                "explanation": "Left pointer starts at index 0 (val 4) and right at index 4 (val 9). Swap 1 interchanges 4 and 9. Pointers advance to index 1 (val 1) and index 3 (val 3). Swap 2 interchanges 1 and 3. Pointers meet at middle index 2 (val 7), so exactly 2 swaps take place."
            },
            {
                "id": 4,
                "question": "A dynamic array doubles its capacity whenever it becomes full. What is the amortized time complexity of performing N consecutive append operations starting from an empty array?",
                "options": [
                    "O(N^2)",
                    "O(N log N)",
                    "O(1) amortized per insert, totaling O(N) time for N inserts",
                    "O(N) per insert"
                ],
                "correctAnswer": 2,
                "explanation": "Even though a single resize operation copying elements takes O(K) time, resizes happen at powers of 2. Summing all copy costs across N appends yields 1 + 2 + 4 + ... + N < 2N operations, resulting in amortized O(1) time per insert."
            },
            {
                "id": 5,
                "question": "Consider these statements on array memory allocation:\n1. CPU cache spatial locality is significantly higher in arrays than in linked lists.\n2. Deleting an element from index 0 of an array of size N takes O(1) time.\n3. Row-major order multidimensional arrays store contiguous rows sequentially in RAM.\n\nWhich statements are TRUE?",
                "options": [
                    "1 and 2 only",
                    "1 and 3 only",
                    "2 and 3 only",
                    "1, 2, and 3"
                ],
                "correctAnswer": 1,
                "explanation": "Statement 1 is true due to contiguous memory allocation. Statement 2 is FALSE because deleting at index 0 requires shifting N-1 remaining elements left, taking O(N) time. Statement 3 is true for row-major array layouts."
            }
        ]
    },
    "dbms — normalization": {
        "topic": "DBMS — Normalization",
        "questions": [
            {
                "id": 1,
                "question": "A table `Orders` has columns `(OrderID, CustomerID, CustomerName, OrderDate)`. `OrderID` is the Primary Key, but `CustomerName` depends solely on `CustomerID`. What normal form does this table violate?",
                "options": [
                    "First Normal Form (1NF)",
                    "Second Normal Form (2NF)",
                    "Third Normal Form (3NF)",
                    "Boyce-Codd Normal Form (BCNF) only"
                ],
                "correctAnswer": 2,
                "explanation": "OrderID -> CustomerID and CustomerID -> CustomerName. Since CustomerName depends on CustomerID (a non-key attribute), a transitive dependency exists (OrderID -> CustomerID -> CustomerName), violating 3NF."
            },
            {
                "id": 2,
                "question": "Table `Enrollments` has composite primary key `(StudentID, CourseID)` and non-key attributes `Grade` and `CourseBuilding`. `Grade` depends on both keys, but `CourseBuilding` depends only on `CourseID`. How should this table be normalized to 2NF?",
                "options": [
                    "Separate `CourseBuilding` into a distinct `Courses(CourseID, CourseBuilding)` table to eliminate partial dependency",
                    "Combine StudentID, CourseID, and CourseBuilding into a single surrogate primary key",
                    "Store CourseBuilding as a comma-separated string in Enrollments",
                    "No changes are needed because CourseBuilding is a non-key attribute"
                ],
                "correctAnswer": 0,
                "explanation": "2NF requires eliminating partial dependencies where a non-key attribute depends on only part of a composite primary key. Moving `CourseBuilding` to a separate `Courses` table keyed by `CourseID` achieves 2NF."
            },
            {
                "id": 3,
                "question": "An e-commerce database stores pre-computed `TotalOrderAmount` inside `Orders` table alongside item rows in `OrderItems`. What is the primary engineering trade-off of this denormalization?",
                "options": [
                    "Faster read/reporting query performance at the cost of potential update anomalies and redundant storage",
                    "Strict 3NF compliance with lower disk storage footprint",
                    "Slower SELECT queries due to excessive SQL JOIN operations",
                    "Automatic elimination of insertion and deletion anomalies"
                ],
                "correctAnswer": 0,
                "explanation": "Denormalization intentionally introduces data redundancy (`TotalOrderAmount`) to avoid expensive runtime aggregation JOINs, speeding up reads at the cost of requiring careful update management."
            },
            {
                "id": 4,
                "question": "A relation `Advisor(StudentID, Subject, AdvisorName)` has dependencies `(StudentID, Subject) -> AdvisorName` and `AdvisorName -> Subject`. Candidate key is `(StudentID, Subject)`. What is the highest normal form satisfied?",
                "options": [
                    "3NF, but NOT BCNF because AdvisorName is not a superkey",
                    "BCNF, but NOT 3NF",
                    "Violates 2NF and 3NF",
                    "Satisfies both 3NF and BCNF"
                ],
                "correctAnswer": 0,
                "explanation": "For dependency `AdvisorName -> Subject`, `Subject` is part of candidate key `(StudentID, Subject)`, satisfying 3NF. However, `AdvisorName` is NOT a superkey, violating BCNF."
            },
            {
                "id": 5,
                "question": "Given relation R(A, B, C, D) with functional dependencies {A -> B, B -> C, C -> D}. Which set of attributes forms a Candidate Key for R?",
                "options": [
                    "{A} only",
                    "{A, B}",
                    "{A, B, C, D}",
                    "{D} only"
                ],
                "correctAnswer": 0,
                "explanation": "Attribute closure {A}+ = {A, B, C, D} because A -> B, B -> C, and C -> D. Since {A}+ contains all attributes in R and no proper subset of {A} derives R, {A} is the minimal candidate key."
            }
        ]
    },
    "python — oop": {
        "topic": "Python — OOP",
        "questions": [
            {
                "id": 1,
                "question": "Consider the following Python snippet:\n```python\nclass Counter:\n    count = 0\n    def __init__(self):\n        Counter.count += 1\n\nc1 = Counter()\nc2 = Counter()\nc1.count = 10\nprint(Counter.count, c1.count, c2.count)\n```\nWhat output is printed?",
                "options": [
                    "2 10 2",
                    "10 10 10",
                    "2 2 2",
                    "2 10 10"
                ],
                "correctAnswer": 0,
                "explanation": "Counter.count is a class attribute incremented to 2 by instantiation. `c1.count = 10` creates an instance attribute shadow on `c1`. `c2` still references class attribute `Counter.count` (2)."
            },
            {
                "id": 2,
                "question": "Which algorithm does Python use to construct Method Resolution Order (MRO) in multiple inheritance hierarchies?",
                "options": [
                    "Depth-First Search (DFS) with left-to-right tree traversal",
                    "C3 Linearization Algorithm",
                    "Breadth-First Search (BFS) graph traversal",
                    "Dijkstra's Shortest Path Algorithm"
                ],
                "correctAnswer": 1,
                "explanation": "Python uses the C3 Linearization algorithm to determine method resolution order (MRO) across multiple inheritance hierarchies while preserving monotonicity."
            },
            {
                "id": 3,
                "question": "What is the primary purpose of Python's name mangling for attributes with double leading underscores (e.g. `self.__secret`)?",
                "options": [
                    "To encrypt the variable value securely in memory",
                    "To prevent attribute name collisions in subclasses by renaming it to `_ClassName__secret`",
                    "To convert the attribute into a read-only static property",
                    "To force mandatory getter and setter property methods"
                ],
                "correctAnswer": 1,
                "explanation": "Name mangling transforms `__secret` into `_ClassName__secret` to prevent accidental attribute overrides or collisions when subclasses define attributes with identical names."
            },
            {
                "id": 4,
                "question": "Which dunder methods must be implemented in a custom class `Vector` to support adding two vectors with `+` and comparing value equality with `==`?",
                "options": [
                    "__add__ and __eq__",
                    "__plus__ and __equals__",
                    "__sum__ and __is__",
                    "__concat__ and __same__"
                ],
                "correctAnswer": 0,
                "explanation": "`__add__(self, other)` handles binary `+` operator overloading, while `__eq__(self, other)` handles `==` equality comparison overloading."
            },
            {
                "id": 5,
                "question": "What happens if a property is created using `@property` without defining a corresponding `@setter`, and a script executes `instance.prop = 50`?",
                "options": [
                    "Python silently ignores the assignment",
                    "Python raises an AttributeError indicating the property has no setter",
                    "Python overwrites the property with a standard instance dictionary variable",
                    "Python converts the property into a static class variable"
                ],
                "correctAnswer": 1,
                "explanation": "Decorating a method with `@property` creates a read-only getter attribute. Attempting to modify a read-only property without a `@setter` raises an `AttributeError` at runtime."
            }
        ]
    },
    "machine learning — linear regression": {
        "topic": "Machine Learning — Linear Regression",
        "questions": [
            {
                "id": 1,
                "question": "In Ordinary Least Squares (OLS) Linear Regression, what loss function is minimized to determine optimal weights and bias?",
                "options": [
                    "Sum of Absolute Errors (L1 Loss)",
                    "Mean Squared Error (MSE / L2 Loss) between predicted and target values",
                    "Binary Cross-Entropy Loss",
                    "Hinge Loss"
                ],
                "correctAnswer": 1,
                "explanation": "OLS Linear Regression minimizes Mean Squared Error (MSE), which computes the average squared difference between predictions and ground-truth target values."
            },
            {
                "id": 2,
                "question": "A linear regression model exhibits high variance and severe overfitting due to feature multicollinearity. Which regularization technique penalizes squared coefficient magnitudes without setting them to exact zero?",
                "options": [
                    "Lasso Regression (L1 regularization)",
                    "Ridge Regression (L2 regularization)",
                    "Unregularized Polynomial Expansion",
                    "Decision Tree Pruning"
                ],
                "correctAnswer": 1,
                "explanation": "Ridge Regression (L2 regularization) adds a penalty proportional to squared weight magnitudes (lambda * sum(w_i^2)), shrinking coefficients smoothly toward zero to combat multicollinearity."
            },
            {
                "id": 3,
                "question": "A diagnostic residual plot shows residual variance widening significantly as predicted target values increase (funnel pattern). Which assumption of linear regression is violated?",
                "options": [
                    "Homoscedasticity (constant variance of errors)",
                    "Linearity of relationships",
                    "Multicollinearity independence",
                    "Normality of features"
                ],
                "correctAnswer": 0,
                "explanation": "Homoscedasticity assumes residual variance remains constant across all predicted values. A widening funnel shape indicates heteroscedasticity."
            },
            {
                "id": 4,
                "question": "When training linear regression via Gradient Descent, Feature A ranges from 0 to 1 while Feature B ranges from 1,000 to 1,000,000. What is the consequence of failing to scale these features?",
                "options": [
                    "Loss function contours become elongated ellipses, leading to slow, oscillating convergence",
                    "The closed-form normal equation calculation fails",
                    "Feature A dominates weight updates artificially",
                    "The model automatically converts to Logistic Regression"
                ],
                "correctAnswer": 0,
                "explanation": "Unscaled features produce highly skewed, elliptical loss surfaces. Gradient descent steps oscillate wildly along steep gradients of large features, slowing convergence."
            },
            {
                "id": 5,
                "question": "You evaluate a multiple linear regression model with R^2 = 0.85 and add 5 random noise features to the dataset. What happens to R^2 versus Adjusted R^2?",
                "options": [
                    "Both R^2 and Adjusted R^2 will decrease",
                    "R^2 will never decrease (and may slightly increase), while Adjusted R^2 will decrease due to the penalty for irrelevant features",
                    "R^2 drops to zero while Adjusted R^2 stays constant",
                    "Adjusted R^2 increases because total feature count increased"
                ],
                "correctAnswer": 1,
                "explanation": "Standard R^2 never decreases when adding features. Adjusted R^2 includes a penalty factor for feature count (p), decreasing if added features do not improve model fit beyond random chance."
            }
        ]
    }
}


MOCK_PLAN_DATASETS = {
    "operating systems": {
        "topic": "Operating Systems",
        "daysCount": 2,
        "hoursPerDay": 3,
        "schedule": [
            {
                "day": 1,
                "title": "Day 1: Processes, Threads & CPU Scheduling",
                "sessions": [
                    {
                        "id": "1-1",
                        "time": "09:00 - 10:00",
                        "topic": "Processes vs Threads & State Transitions",
                        "priority": "High",
                        "duration": "60 mins",
                        "completed": False
                    },
                    {
                        "id": "1-2",
                        "time": "10:15 - 11:15",
                        "topic": "CPU Scheduling Algorithms (FCFS, SJF, Round Robin)",
                        "priority": "High",
                        "duration": "60 mins",
                        "completed": False
                    },
                    {
                        "id": "1-3",
                        "time": "11:30 - 12:30",
                        "topic": "Process Synchronization & Semaphores",
                        "priority": "Medium",
                        "duration": "60 mins",
                        "completed": False
                    }
                ]
            },
            {
                "day": 2,
                "title": "Day 2: Memory Management, Paging & Deadlocks",
                "sessions": [
                    {
                        "id": "2-1",
                        "time": "09:00 - 10:00",
                        "topic": "Memory Management & Paging Concepts",
                        "priority": "High",
                        "duration": "60 mins",
                        "completed": False
                    },
                    {
                        "id": "2-2",
                        "time": "10:15 - 11:15",
                        "topic": "Virtual Memory, TLB & Page Replacement Algorithms",
                        "priority": "High",
                        "duration": "60 mins",
                        "completed": False
                    },
                    {
                        "id": "2-3",
                        "time": "11:30 - 12:30",
                        "topic": "Deadlocks Prevention & Mock Revision Quiz",
                        "priority": "Medium",
                        "duration": "60 mins",
                        "completed": False
                    }
                ]
            }
        ]
    }
}


def normalize_topic_key(topic: str) -> str:
    """Normalize topic string for lookups."""
    if not topic:
        return ""
    # Normalize all dash variants (em-dash, en-dash, hyphen) to a standard separator
    result = topic.strip().lower()
    result = result.replace("\u2014", " ").replace("\u2013", " ").replace("-", " ")
    # Collapse multiple spaces
    result = " ".join(result.split())
    return result


def generate_fallback_study(topic: str, difficulty: str = "Intermediate", mode: str = "Learn") -> dict:
    """Return pre-built mock or dynamically generated study material for any topic."""
    norm = normalize_topic_key(topic)
    
    # Direct match against pre-built datasets
    for key, value in MOCK_STUDY_DATASETS.items():
        norm_key = normalize_topic_key(key)
        if norm_key in norm or norm in norm_key:
            data = value.copy()
            data["difficulty"] = difficulty
            data["mode"] = mode
            return data

    # Clean display title
    display_title = topic.strip().title()

    # Dynamic fallback generator for unknown topics
    return {
        "topic": display_title,
        "difficulty": difficulty,
        "mode": mode,
        "overview": f"{display_title} is a fundamental concept in computing and technical study. It encompasses core principles, operational structures, and practical methodologies required to solve real-world engineering problems effectively.",
        "keyConcepts": [
            {
                "title": "FOUNDATIONAL DEFINITION",
                "description": f"The core underlying model and basic building block of {display_title}."
            },
            {
                "title": "CORE ARCHITECTURE",
                "description": f"How components interaction and workflow are structured within {display_title} systems."
            },
            {
                "title": "EXECUTION PROCESS",
                "description": f"The step-by-step logic used to execute operations in {display_title}."
            },
            {
                "title": "OPTIMIZATION STRATEGY",
                "description": f"Best practices for maximizing performance and minimizing overhead in {display_title}."
            }
        ],
        "realWorldExample": f"Think of {display_title} like an organized postal sorting facility. Incoming requests are categorized, verified, mapped to specific destinations, and processed efficiently without clutter.",
        "commonMistakes": [
            f"Overlooking boundary cases and edge constraints in {display_title}.",
            f"Confusing structural definitions with runtime behavior in {display_title}.",
            "Applying complex advanced patterns before mastering basic mechanics."
        ],
        "rememberThis": f"💡 REMEMBER: Master the core definitions of {display_title} first before optimizing performance!",
        "quickRevision": [
            f"Understand the main objective of {display_title}.",
            f"Identify the key inputs, outputs, and transformations in {display_title}.",
            f"Know the primary time and space complexities involved.",
            f"Recognize common failure modes and exceptions.",
            f"Be ready to explain {display_title} using a simple real-world analogy."
        ],
        "practiceQuestions": [
            {
                "question": f"What is the primary purpose of {display_title}?",
                "answer": f"The primary purpose of {display_title} is to provide a structured, efficient mechanism to handle domain requirements effectively."
            },
            {
                "question": f"How does {display_title} handle unexpected edge cases?",
                "answer": f"Through explicit boundary validation, error handling mechanisms, and structured execution fallbacks."
            }
        ]
    }


MOCK_PLAN_DATASETS = {
    "operating systems": {
        "topic": "Operating Systems",
        "daysCount": 2,
        "hoursPerDay": 3,
        "schedule": [
            {
                "day": 1,
                "title": "Day 1: Processes, Threads & CPU Scheduling",
                "sessions": [
                    {
                        "id": "1-1",
                        "time": "09:00 - 10:00",
                        "topic": "Processes vs Threads & State Transitions",
                        "priority": "High",
                        "duration": "60 mins",
                        "completed": False
                    },
                    {
                        "id": "1-2",
                        "time": "10:15 - 11:15",
                        "topic": "CPU Scheduling Algorithms (FCFS, SJF, Round Robin)",
                        "priority": "High",
                        "duration": "60 mins",
                        "completed": False
                    },
                    {
                        "id": "1-3",
                        "time": "11:30 - 12:30",
                        "topic": "Process Synchronization & Semaphores",
                        "priority": "Medium",
                        "duration": "60 mins",
                        "completed": False
                    }
                ]
            },
            {
                "day": 2,
                "title": "Day 2: Memory Management, Paging & Deadlocks",
                "sessions": [
                    {
                        "id": "2-1",
                        "time": "09:00 - 10:00",
                        "topic": "Memory Management & Paging Concepts",
                        "priority": "High",
                        "duration": "60 mins",
                        "completed": False
                    },
                    {
                        "id": "2-2",
                        "time": "10:15 - 11:15",
                        "topic": "Virtual Memory, TLB & Page Replacement Algorithms",
                        "priority": "High",
                        "duration": "60 mins",
                        "completed": False
                    },
                    {
                        "id": "2-3",
                        "time": "11:30 - 12:30",
                        "topic": "Deadlocks Prevention & Mock Revision Quiz",
                        "priority": "Medium",
                        "duration": "60 mins",
                        "completed": False
                    }
                ]
            }
        ]
    }
}


def normalize_topic_key(topic: str) -> str:
    """Normalize topic string for lookups."""
    if not topic:
        return ""
    # Normalize all dash variants (em-dash, en-dash, hyphen) to a standard separator
    result = topic.strip().lower()
    result = result.replace("—", " ").replace("–", " ").replace("-", " ")
    # Collapse multiple spaces
    result = " ".join(result.split())
    return result


def generate_fallback_study(topic: str, difficulty: str = "Intermediate", mode: str = "Learn") -> dict:
    """Return pre-built mock or dynamically generated study material for any topic."""
    norm = normalize_topic_key(topic)
    
    # Direct match against pre-built datasets
    for key, value in MOCK_STUDY_DATASETS.items():
        norm_key = normalize_topic_key(key)
        if norm_key in norm or norm in norm_key:
            data = value.copy()
            data["difficulty"] = difficulty
            data["mode"] = mode
            return data

    # Clean display title
    display_title = topic.strip().title()

    # Dynamic fallback generator for unknown topics
    return {
        "topic": display_title,
        "difficulty": difficulty,
        "mode": mode,
        "overview": f"{display_title} is a core discipline in modern engineering. Mastering it requires understanding conceptual principles, architectural trade-offs, and practical operational execution.",
        "keyConcepts": [
            {
                "title": "FOUNDATIONAL ARCHITECTURE",
                "description": f"The core underlying model and component relationships in {display_title}."
            },
            {
                "title": "OPERATIONAL WORKFLOW",
                "description": f"How input state transforms into target output within {display_title} systems."
            },
            {
                "title": "PERFORMANCE OPTIMIZATION",
                "description": f"Techniques for reducing execution latency and resource overhead in {display_title}."
            },
            {
                "title": "BOUNDARY CONDITIONS & EDGE CASES",
                "description": f"Managing exceptional states, failure modes, and corner scenarios in {display_title}."
            }
        ],
        "realWorldExample": f"Consider a high-throughput distribution hub where items arrive, get classified by strict protocols, and route to target destinations without bottlenecking central resources.",
        "commonMistakes": [
            f"Confounding structural definitions with runtime behavior in {display_title}.",
            f"Neglecting edge constraints and boundary input validation in {display_title}.",
            "Premature optimization before establishing correct baseline invariants."
        ],
        "rememberThis": f"💡 REMEMBER: Analyze system trade-offs and edge conditions in {display_title} before tuning performance!",
        "quickRevision": [
            f"Identify primary inputs, transformations, and outputs of {display_title}.",
            f"Analyze asymptotic time and space complexity characteristics.",
            f"Evaluate architectural trade-offs under peak workloads.",
            f"Recognize common failure modes and boundary exceptions.",
            f"Be ready to explain {display_title} through concrete engineering scenarios."
        ],
        "practiceQuestions": [
            {
                "question": f"In a high-throughput production system utilizing {display_title}, what architectural trade-off arises when scaling capacity?",
                "answer": f"Increasing throughput often trades off memory utilization against execution latency. System designers must optimize caching and boundary validation to prevent bottlenecking."
            },
            {
                "question": f"How does {display_title} handle edge-case boundary inputs during runtime?",
                "answer": f"Robust implementations enforce explicit guard checks, defensive input validation, and structured error handling to prevent uncaught runtime exceptions."
            }
        ]
    }


def generate_fallback_quiz(topic: str, difficulty: str = "Intermediate") -> dict:
    """Return pre-built mock or dynamically generated professor-level 5-question quiz for any topic."""
    norm = normalize_topic_key(topic)
    
    for key, value in MOCK_QUIZ_DATASETS.items():
        norm_key = normalize_topic_key(key)
        if norm_key in norm or norm in norm_key:
            return value

    display_title = topic.strip().title()
    return {
        "topic": display_title,
        "questions": [
            {
                "id": 1,
                "question": f"In real-world applications of {display_title}, which primary operational constraint or trade-off must engineers evaluate first?",
                "options": [
                    f"Execution latency vs memory/resource overhead in {display_title}",
                    "Hardware monitor resolution compatibility",
                    "Keyboard key mapping standard",
                    "Network router IP assignment protocol"
                ],
                "correctAnswer": 0,
                "explanation": f"When implementing {display_title}, balancing computational efficiency, execution time, and memory overhead is the primary engineering trade-off."
            },
            {
                "id": 2,
                "question": f"A system utilizing {display_title} experiences unexpected degraded throughput under peak load. What is the most likely root cause?",
                "options": [
                    f"Suboptimal boundary condition handling or unindexed resource lookups in {display_title}",
                    "Using standard UTF-8 text encoding",
                    "Excessive display color accuracy",
                    "Operating System clock time drift"
                ],
                "correctAnswer": 0,
                "explanation": f"Under heavy load, unindexed lookups or unoptimized edge-case handling in {display_title} lead to performance bottlenecks."
            },
            {
                "id": 3,
                "question": f"Which statement accurately distinguishes {display_title} from alternative structural approaches?",
                "options": [
                    f"{display_title} provides targeted abstractions for specific workflows, whereas generic alternatives introduce redundant overhead",
                    f"{display_title} eliminates all hardware CPU cycles completely",
                    f"{display_title} requires manual physical RAM modification",
                    "There are no operational differences compared to basic unstructured scripts"
                ],
                "correctAnswer": 0,
                "explanation": f"{display_title} optimizes domain-specific operations by enforcing structured guarantees and modular abstractions."
            },
            {
                "id": 4,
                "question": f"Consider a technical interview scenario involving {display_title}: What occurs if an invalid input boundary condition is supplied during execution?",
                "options": [
                    f"If guard clauses or validation are absent, an uncaught exception or runtime failure occurs",
                    "The system automatically rewrites the execution code",
                    "The hardware memory self-heals without throwing exceptions",
                    "The process converts into a background database query"
                ],
                "correctAnswer": 0,
                "explanation": "Robust software design requires explicit boundary validation; missing guard checks cause uncaught exceptions."
            },
            {
                "id": 5,
                "question": f"When evaluating two competing implementations of {display_title}, which diagnostic metric provides the most reliable comparison?",
                "options": [
                    "Asymptotic time and space complexity analysis (Big-O)",
                    "Total number of inline comment lines",
                    "File size of the source code document",
                    "Alphabetical order of function names"
                ],
                "correctAnswer": 0,
                "explanation": "Asymptotic analysis (Big-O) measures how execution time and memory scale relative to input size."
            }
        ]
    }


def generate_fallback_plan(topic: str, days: int = 2, hours_per_day: int = 3) -> dict:
    """Return pre-built mock or dynamically generated revision plan."""
    norm = normalize_topic_key(topic)
    
    for key, value in MOCK_PLAN_DATASETS.items():
        norm_key = normalize_topic_key(key)
        if norm_key in norm or norm in norm_key:
            return value

    display_title = topic.strip().title()
    schedule = []
    
    topics_per_day = [
        ["Fundamentals & Core Definitions", "Primary Architecture & Workflows", "Key Formulae & Mechanics"],
        ["Advanced Optimization & Trade-offs", "Common Edge Cases & Pitfalls", "Full Practice Quiz & Revision"],
        ["Deep-Dive Problem Solving", "Mock Exam Questions", "Final Rapid Review"]
    ]

    for d in range(1, max(1, days) + 1):
        day_topics = topics_per_day[(d - 1) % len(topics_per_day)]
        sessions = []
        start_hour = 9
        
        for idx, s_topic in enumerate(day_topics):
            session_time = f"{start_hour:02d}:00 - {(start_hour + 1):02d}:00"
            start_hour += 1
            sessions.append({
                "id": f"{d}-{idx+1}",
                "time": session_time,
                "topic": f"{display_title}: {s_topic}",
                "priority": "High" if idx == 0 else ("Medium" if idx == 1 else "Low"),
                "duration": f"{hours_per_day // 3 or 1} hour(s)",
                "completed": False
            })
            
        schedule.append({
            "day": d,
            "title": f"Day {d}: {display_title} - Core Review {d}",
            "sessions": sessions
        })

    return {
        "topic": display_title,
        "daysCount": days,
        "hoursPerDay": hours_per_day,
        "schedule": schedule
    }
