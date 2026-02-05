import random

TECH_QUESTIONS = [

# =========================
# OS + CORE CS
# =========================
{
  "id": 1,
  "question": "Explain the difference between a process and a thread.",
  "keywords": ["process", "thread", "memory", "context switch", "lightweight"]
},
{
  "id": 2,
  "question": "What is a deadlock?",
  "keywords": ["deadlock", "mutual exclusion", "hold and wait", "circular wait"]
},
{
  "id": 3,
  "question": "What is virtual memory?",
  "keywords": ["virtual memory", "paging", "swap", "disk"]
},
{
  "id": 4,
  "question": "Explain CPU scheduling.",
  "keywords": ["cpu scheduling", "fcfs", "round robin", "priority"]
},
{
  "id": 5,
  "question": "What is a semaphore?",
  "keywords": ["semaphore", "synchronization", "critical section"]
},

# =========================
# DBMS
# =========================
{
  "id": 6,
  "question": "What is normalization in DBMS?",
  "keywords": ["normalization", "redundancy", "1nf", "2nf", "3nf"]
},
{
  "id": 7,
  "question": "Difference between primary key and foreign key?",
  "keywords": ["primary key", "foreign key", "unique", "referential"]
},
{
  "id": 8,
  "question": "What is indexing?",
  "keywords": ["indexing", "search", "b-tree", "performance"]
},
{
  "id": 9,
  "question": "Explain ACID properties.",
  "keywords": ["acid", "atomicity", "consistency", "isolation", "durability"]
},
{
  "id": 10,
  "question": "What is a join?",
  "keywords": ["join", "inner join", "left join", "tables"]
},

# =========================
# OOPS
# =========================
{
  "id": 11,
  "question": "Explain encapsulation.",
  "keywords": ["encapsulation", "data hiding", "private"]
},
{
  "id": 12,
  "question": "Difference between abstraction and encapsulation?",
  "keywords": ["abstraction", "encapsulation", "interface", "implementation"]
},
{
  "id": 13,
  "question": "What is polymorphism?",
  "keywords": ["polymorphism", "overloading", "overriding"]
},
{
  "id": 14,
  "question": "Explain inheritance.",
  "keywords": ["inheritance", "reusability", "parent", "child"]
},
{
  "id": 15,
  "question": "What is an interface?",
  "keywords": ["interface", "contract", "implementation"]
},

# =========================
# DSA
# =========================
{
  "id": 16,
  "question": "What is a stack?",
  "keywords": ["stack", "lifo", "push", "pop"]
},
{
  "id": 17,
  "question": "Difference between array and linked list?",
  "keywords": ["array", "linked list", "memory", "access"]
},
{
  "id": 18,
  "question": "What is a binary search?",
  "keywords": ["binary search", "sorted", "log n"]
},
{
  "id": 19,
  "question": "Explain recursion.",
  "keywords": ["recursion", "base case", "call stack"]
},
{
  "id": 20,
  "question": "What is time complexity?",
  "keywords": ["time complexity", "big o", "performance"]
},

# =========================
# WEB + APIs
# =========================
{
  "id": 21,
  "question": "What is REST API?",
  "keywords": ["rest", "http", "stateless", "api"]
},
{
  "id": 22,
  "question": "Difference between GET and POST?",
  "keywords": ["get", "post", "http", "data"]
},
{
  "id": 23,
  "question": "What is HTTP status code?",
  "keywords": ["http", "status code", "200", "404"]
},
{
  "id": 24,
  "question": "What is middleware?",
  "keywords": ["middleware", "request", "response"]
},
{
  "id": 25,
  "question": "What is CORS?",
  "keywords": ["cors", "security", "cross origin"]
},

# =========================
# PYTHON / PROGRAMMING
# =========================
{
  "id": 26,
  "question": "What is a list comprehension?",
  "keywords": ["list comprehension", "python", "loop"]
},
{
  "id": 27,
  "question": "Difference between list and tuple?",
  "keywords": ["list", "tuple", "mutable", "immutable"]
},
{
  "id": 28,
  "question": "What is a decorator?",
  "keywords": ["decorator", "function", "wrapper"]
},
{
  "id": 29,
  "question": "What is exception handling?",
  "keywords": ["exception", "try", "except"]
},
{
  "id": 30,
  "question": "Explain garbage collection.",
  "keywords": ["garbage collection", "memory", "cleanup"]
},

# =========================
# MACHINE LEARNING (BASIC)
# =========================
{
  "id": 31,
  "question": "What is overfitting?",
  "keywords": ["overfitting", "training data", "generalization"]
},
{
  "id": 32,
  "question": "Difference between supervised and unsupervised learning?",
  "keywords": ["supervised", "unsupervised", "labels"]
},
{
  "id": 33,
  "question": "What is accuracy?",
  "keywords": ["accuracy", "prediction", "metrics"]
},
{
  "id": 34,
  "question": "Explain train-test split.",
  "keywords": ["train", "test", "data split"]
},
{
  "id": 35,
  "question": "What is regression?",
  "keywords": ["regression", "continuous", "prediction"]
},

# =========================
# SYSTEM DESIGN (BASIC)
# =========================
{
  "id": 36,
  "question": "What is scalability?",
  "keywords": ["scalability", "load", "users"]
},
{
  "id": 37,
  "question": "Difference between horizontal and vertical scaling?",
  "keywords": ["horizontal", "vertical", "scaling"]
},
{
  "id": 38,
  "question": "What is caching?",
  "keywords": ["caching", "performance", "memory"]
},
{
  "id": 39,
  "question": "What is a load balancer?",
  "keywords": ["load balancer", "traffic", "servers"]
},
{
  "id": 40,
  "question": "What is latency?",
  "keywords": ["latency", "delay", "response"]
},

# =========================
# GENERAL INTERVIEW QUESTIONS
# =========================
{
  "id": 41,
  "question": "Explain your final year project.",
  "keywords": ["project", "problem", "solution"]
},
{
  "id": 42,
  "question": "What challenges did you face in your project?",
  "keywords": ["challenges", "solution", "learning"]
},
{
  "id": 43,
  "question": "How do you debug code?",
  "keywords": ["debug", "logs", "testing"]
},
{
  "id": 44,
  "question": "What is version control?",
  "keywords": ["git", "version control", "repository"]
},
{
  "id": 45,
  "question": "Explain SDLC.",
  "keywords": ["sdlc", "development", "testing"]
},

# =========================
# ADVANCED (OPTIONAL)
# =========================
{
  "id": 46,
  "question": "What is multithreading?",
  "keywords": ["multithreading", "parallel", "threads"]
},
{
  "id": 47,
  "question": "What is a race condition?",
  "keywords": ["race condition", "concurrency", "shared"]
},
{
  "id": 48,
  "question": "Explain CAP theorem.",
  "keywords": ["cap theorem", "consistency", "availability"]
},
{
  "id": 49,
  "question": "What is microservices architecture?",
  "keywords": ["microservices", "services", "independent"]
},
{
  "id": 50,
  "question": "Explain CI/CD.",
  "keywords": ["ci cd", "automation", "deployment"]
}
]

def get_random_technical_questions(n=5):
    return random.sample(TECH_QUESTIONS, n)
def evaluate_answer(user_answer, keywords):
    score = 0
    for word in keywords:
        if word.lower() in user_answer.lower():
            score += 1

    return min(score, len(keywords))