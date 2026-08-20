---
name: code-review
description: Conduct comprehensive code and architecture reviews using structured checklists covering architecture, code quality, security, performance, testing, and skills collection evaluation
---

# Code Review Skill

Use this skill to perform systematic code reviews across all quality dimensions.

## Overview

Review categories covered:
- **Architecture Reviews** - System design patterns, microservice guidelines, domain-driven design, event-driven architecture
- **Code Quality Reviews** - Code structure, design patterns, SOLID principles, clean code
- **Security Reviews** - OWASP Top 10, input validation, authentication/authorization, data protection
- **Performance Reviews** - Database query optimization, caching, resource usage, scalability
- **Testing Reviews** - Test coverage, patterns, integration testing, mock usage
- **Documentation Reviews** - API docs completeness, comment quality, architecture decision records

---

## Architecture Review Checklist

### System Architecture Review

**Domain Design**
- [ ] **Clear domain boundaries** - Are domain contexts well-defined and separated?
- [ ] **Aggregate design** - Do aggregates maintain consistency boundaries?
- [ ] **Entity relationships** - Are relationships between entities appropriate?
- [ ] **Value objects** - Are immutable value objects used where appropriate?
- [ ] **Domain services** - Are domain operations properly encapsulated?

**Layered Architecture**
- [ ] **Layer separation** - Are concerns properly separated across layers?
- [ ] **Dependency direction** - Do dependencies point toward the domain core?
- [ ] **Interface segregation** - Are interfaces focused and minimal?
- [ ] **Abstraction levels** - Is each layer at the appropriate abstraction level?

**Event-Driven Architecture**
- [ ] **Event design** - Are events well-designed and versioned?
- [ ] **Event sourcing** - Is event sourcing used appropriately?
- [ ] **Saga patterns** - Are long-running processes handled correctly?
- [ ] **Event ordering** - Is event ordering handled where necessary?
- [ ] **Idempotency** - Are event handlers idempotent?

**Microservice Architecture**
- [ ] **Service boundaries** - Are service boundaries aligned with domain boundaries?
- [ ] **Data ownership** - Does each service own its data?
- [ ] **Communication patterns** - Are sync/async patterns used appropriately?
- [ ] **Fault tolerance** - Are failures handled gracefully?
- [ ] **Service discovery** - Is service discovery implemented correctly?

**Database Architecture**
- [ ] **Schema design** - Is the database schema normalized appropriately?
- [ ] **Indexing strategy** - Are indexes optimized for query patterns?
- [ ] **Migration strategy** - Are schema migrations backward-compatible?
- [ ] **Data consistency** - Is data consistency maintained across transactions?
- [ ] **Audit trails** - Are changes tracked for compliance?

**Security Architecture**
- [ ] **Authentication** - Is authentication implemented securely?
- [ ] **Authorization** - Are permissions properly enforced?
- [ ] **Input validation** - Is all input validated and sanitized?
- [ ] **Data encryption** - Is sensitive data encrypted at rest and in transit?
- [ ] **Secret management** - Are secrets stored and managed securely?

### Pattern Recognition

**Good Patterns to Look For**
- Single Responsibility Principle adherence
- Dependency Injection usage
- Command Query Responsibility Segregation (CQRS)
- Repository pattern for data access
- Factory patterns for object creation
- Strategy pattern for algorithm selection
- Observer pattern for event handling

**Anti-Patterns to Flag**
- God objects (classes doing too much)
- Circular dependencies
- Tight coupling between layers
- Anemic domain models
- Large transaction boundaries
- Synchronous communication everywhere
- Shared databases between services

### Quality Metrics

**Complexity Indicators**
- Cyclomatic complexity per method/class
- Lines of code per class/method
- Number of dependencies per class
- Depth of inheritance hierarchies

**Architecture Metrics**
- Service coupling and cohesion
- API versioning compliance
- Error handling coverage
- Performance under load

---

## Code Quality Review Checklist

### Code Structure Review

**Class Design**
- [ ] **Single Responsibility** - Does each class have one clear purpose?
- [ ] **Appropriate Size** - Are classes neither too large nor too small?
- [ ] **Cohesion** - Do class members work together toward the same goal?
- [ ] **Encapsulation** - Are internal details properly hidden?
- [ ] **Immutability** - Are objects immutable where appropriate?

**Method Design**
- [ ] **Method Length** - Are methods concise and focused (< 20-30 lines)?
- [ ] **Parameter Count** - Do methods have reasonable parameter counts (< 5)?
- [ ] **Return Types** - Are return types appropriate and consistent?
- [ ] **Side Effects** - Are side effects minimized and documented?
- [ ] **Pure Functions** - Are functions pure where possible?

**Naming Conventions**
- [ ] **Descriptive Names** - Do names clearly express intent?
- [ ] **Consistent Style** - Is naming consistent across the codebase?
- [ ] **Domain Language** - Does naming reflect the domain vocabulary?
- [ ] **Avoid Abbreviations** - Are abbreviations avoided or well-known?
- [ ] **Boolean Naming** - Do boolean variables start with `is`, `has`, `can`?

### Design Patterns Review

**SOLID Principles**
- [ ] **S** - Single Responsibility Principle applied
- [ ] **O** - Open/Closed Principle followed
- [ ] **L** - Liskov Substitution Principle respected
- [ ] **I** - Interface Segregation Principle used
- [ ] **D** - Dependency Inversion Principle implemented

**Design Pattern Usage**
- [ ] **Appropriate Patterns** - Are design patterns used correctly?
- [ ] **No Over-Engineering** - Are patterns only used when beneficial?
- [ ] **Factory Usage** - Are factories used for complex object creation?
- [ ] **Strategy Pattern** - Is strategy pattern used for algorithm variation?
- [ ] **Observer Pattern** - Is observer pattern used for event handling?

### Error Handling

**Exception Management**
- [ ] **Specific Exceptions** - Are specific exception types used?
- [ ] **Exception Messages** - Do exceptions have meaningful messages?
- [ ] **Resource Cleanup** - Are resources properly cleaned up?
- [ ] **Fail-Fast Principle** - Does code fail quickly when errors occur?
- [ ] **Exception Translation** - Are low-level exceptions translated?

**Validation**
- [ ] **Input Validation** - Is all input validated at boundaries?
- [ ] **Null Checks** - Are null checks performed where needed?
- [ ] **Range Validation** - Are numeric ranges validated?
- [ ] **Business Rule Validation** - Are business rules enforced?
- [ ] **Guard Clauses** - Are guard clauses used for preconditions?

### Performance Considerations

**Algorithm Efficiency**
- [ ] **Time Complexity** - Is algorithmic complexity appropriate?
- [ ] **Space Complexity** - Is memory usage optimized?
- [ ] **Data Structures** - Are appropriate data structures used?
- [ ] **Lazy Loading** - Is lazy loading used where beneficial?
- [ ] **Caching** - Are expensive operations cached?

**Resource Management**
- [ ] **Connection Pools** - Are connection pools used for databases?
- [ ] **Stream Handling** - Are streams properly closed?
- [ ] **Memory Leaks** - Are potential memory leaks avoided?
- [ ] **Thread Safety** - Is thread safety addressed where needed?

### Testability

- [ ] **Dependency Injection** - Are dependencies injectable?
- [ ] **Mock-Friendly** - Can dependencies be easily mocked?
- [ ] **Pure Functions** - Are functions deterministic and pure?
- [ ] **Test Utilities** - Are test utilities provided where helpful?
- [ ] **Test Data** - Is test data setup clean and maintainable?

### Code Smells to Flag

**Common Code Smells**
- **Long Method** - Methods longer than 30 lines
- **Large Class** - Classes with too many responsibilities
- **Long Parameter List** - Methods with > 5 parameters
- **Duplicate Code** - Repeated logic across multiple places
- **Dead Code** - Unused methods, variables, or classes
- **Magic Numbers** - Unexplained numeric constants
- **Feature Envy** - Class using methods of another class excessively
- **Data Clumps** - Groups of data that appear together frequently

**Refactoring Suggestions**
- Extract Method - Break down large methods
- Extract Class - Split large classes
- Introduce Parameter Object - Group related parameters
- Replace Magic Number with Constant - Use named constants
- Remove Dead Code - Delete unused code

---

## Security Review

- [ ] Input validation and sanitization (no raw user input to DB/commands)
- [ ] Authentication implemented securely
- [ ] Authorization enforced at service layer
- [ ] Sensitive data (PII, secrets) never logged in plaintext
- [ ] Secrets via environment variables / secret manager (not hardcoded)

---

## Performance Review

- [ ] N+1 query problems eliminated
- [ ] Indexes match query patterns
- [ ] Caching strategy appropriate for data volatility
- [ ] No synchronous calls where async would suffice

---

## Testing Review

- [ ] Unit tests cover business logic branches
- [ ] Integration tests use real infrastructure (no mocks for DB)
- [ ] Event handlers tested for idempotency
- [ ] Guard conditions tested with boundary values

---

## Skills Collection Review Checklist

### Skills Quality Review

**Content Quality**
- [ ] **Abstraction Level** - Are skills generic enough to be reused across projects?
- [ ] **Template Quality** - Can templates be easily customized for different contexts?
- [ ] **Documentation Completeness** - Is each skill well-documented with usage examples?
- [ ] **Pattern Clarity** - Are patterns clearly explained with rationale?
- [ ] **Best Practices** - Do skills demonstrate industry best practices?

**Reusability Assessment**
- [ ] **Generic Implementation** - Are project-specific details removed?
- [ ] **Parameterization** - Are configurable elements clearly identified?
- [ ] **Customization Points** - Are extension points well-defined?
- [ ] **Multiple Contexts** - Can skills be applied to different domains?
- [ ] **Tool Independence** - Are skills not tied to specific tools/frameworks unnecessarily?

**Structure and Organization**
- [ ] **Logical Categorization** - Are skills organized by functional domain?
- [ ] **Consistent Naming** - Do file names follow consistent conventions?
- [ ] **Directory Structure** - Is the directory structure intuitive?
- [ ] **Cross-References** - Are related skills properly linked?
- [ ] **Dependency Documentation** - Are skill dependencies clearly stated?

### Template Evaluation

**Code Templates**
- [ ] **Compilation** - Do Java templates compile without errors?
- [ ] **Imports** - Are all necessary imports included?
- [ ] **Placeholders** - Are customization points clearly marked?
- [ ] **Comments** - Are template sections well-commented?
- [ ] **Example Usage** - Are usage examples provided?

**Configuration Templates**
- [ ] **Valid Syntax** - Are YAML/JSON templates syntactically correct?
- [ ] **Environment Variables** - Are environment variable patterns clear?
- [ ] **Default Values** - Are sensible defaults provided?
- [ ] **Documentation** - Are configuration options documented?

**Documentation Templates**
- [ ] **Completeness** - Do documentation templates cover all necessary sections?
- [ ] **Markdown Formatting** - Is markdown properly formatted?
- [ ] **Examples** - Are concrete examples provided?

### Pattern Analysis

**Architectural Patterns**
- [ ] **Proven Patterns** - Are these established, battle-tested patterns?
- [ ] **Context Appropriateness** - Is pattern usage context clearly defined?
- [ ] **Trade-offs** - Are pattern trade-offs documented?
- [ ] **Alternatives** - Are alternative approaches mentioned?

**Implementation Patterns**
- [ ] **Code Quality** - Do patterns demonstrate high code quality?
- [ ] **Error Handling** - Is error handling properly implemented?
- [ ] **Testing** - Are patterns testable and include test examples?
- [ ] **Performance** - Are performance considerations addressed?
- [ ] **Security** - Are security best practices followed?

### Skills Metrics

**Coverage Assessment**
- [ ] **Domain Coverage** - Are all major architectural domains covered?
- [ ] **Skill Gaps** - Are there any obvious gaps in the skill collection?
- [ ] **Redundancy** - Is there unnecessary duplication between skills?
- [ ] **Completeness** - Are skills complete enough to be useful?

---

## Review Priority Order

**High Priority** (must address before approval)
1. Business logic correctness
2. Security boundaries (auth/authz)
3. Data consistency and transaction boundaries
4. Error handling and exception management

**Medium Priority**
1. Configuration management
2. Logging and observability
3. Test coverage

**Nice to Have**
1. Naming conventions
2. Inline comments
3. Code organization

---

## Review Output Template

```markdown
## Code Review - [Component Name]

**Reviewer:** [Name]
**Date:** [Date]
**Status:** APPROVED | NEEDS_CHANGES | REJECTED

### Strengths
- [Positive aspects]

### Issues Found
1. **[Category]** - [Description]
   - **Impact:** High/Medium/Low
   - **Recommendation:** [Specific action]

### Required Changes
- [ ] [Critical change]

### Sign-off
- [ ] Architecture approved
- [ ] Security review passed
- [ ] Performance requirements met
```
