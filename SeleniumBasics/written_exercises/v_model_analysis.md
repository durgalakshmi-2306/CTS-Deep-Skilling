## Task 1: V-Model Mapping
# SDLC vs TDLC – V-Model & Agile QA Integration
                 SDLC (Development)

             Requirements
                  |
            System Design
                  |
         Architecture Design
                  |
            Module Design
                  |
               Coding
                  |
---------------------------------------------
                  |
             Unit Testing
                  |
         Integration Testing
                  |
           System Testing
                  |
        Acceptance Testing

              TDLC (Testing)

## SDLC ↔ TDLC Mapping

| SDLC Phase | TDLC Phase | Test Artifact Produced |
|------------|------------|------------------------|
| Requirements | Acceptance Testing | Acceptance Test Plan |
| System Design | System Testing | System Test Cases |
| Architecture Design | Integration Testing | Integration Test Plan |
| Module Design | Unit Testing | Unit Test Cases |
| Coding | Unit, Integration, System & Acceptance Test Execution | Source Code, Build and Test Execution Results |

## Entry Criteria and Exit Criteria

### Unit Testing

**Entry Criteria**
- Module coding is completed.
- Unit test cases are prepared.

**Exit Criteria**
- All unit test cases executed successfully.
- No critical defects remain.

### Integration Testing

**Entry Criteria**
- Unit testing is completed.
- Modules are integrated.

**Exit Criteria**
- All integration test cases executed.
- No major integration defects remain.

### System Testing

**Entry Criteria**
- Complete application is integrated.
- System test cases are ready.

**Exit Criteria**
- All system test cases executed.
- No critical or high severity defects remain.

### Acceptance Testing

**Entry Criteria**
- System testing is completed.
- Customer is ready to test the application.

**Exit Criteria**
- Customer approves the application.
- Product is ready for release.

## QA Engagement in the Course Management API Project

### 1. Requirements Review

QA reviews the requirements before development starts to identify missing, incorrect, or ambiguous requirements.

### 2. Design Review

QA reviews the system and API design to ensure the design is testable and meets quality standards before coding begins.

## Task 2: Agile QA and Shift-Left Testing

### 1. Problems in the Waterfall Model

In the Waterfall model, testing starts only after development is completed. This causes the following problems for the Course Management API project:

1. **Late Defect Detection**
   - Bugs are found only after development is finished, making them more expensive and time-consuming to fix.

2. **Requirement Misunderstanding**
   - If developers misunderstand the course creation requirements, QA discovers the issue only during testing, leading to rework.

3. **Project Delays**
   - Fixing major defects at the end of the project delays testing and the overall release schedule.

---

### 2. QA Role in Agile Ceremonies

#### Sprint Planning
- Review user stories.
- Define acceptance criteria.
- Estimate testing effort.
- Plan test scenarios.

#### Daily Standup
- Report testing progress.
- Discuss blockers or issues.
- Coordinate with developers to resolve defects.

#### Sprint Review
- Verify completed features.
- Demonstrate tested functionality.
- Confirm user stories meet acceptance criteria.

#### Retrospective
- Discuss what went well.
- Identify testing challenges.
- Suggest improvements for future sprints.

---

### 3. Shift-Left Testing Practices

#### (a) Reviewing Requirements for Testability
QA reviews requirements before development begins to ensure they are complete, clear, and testable.

#### (b) Writing Test Cases Before Code (TDD/BDD)
QA prepares test cases and acceptance criteria before coding starts so developers clearly understand the expected behavior.

#### (c) Static Code Analysis
Developers use static analysis tools to detect coding errors, security issues, and code quality problems before executing the application.

#### (d) API Contract Testing Before Integration
QA verifies that API request and response formats follow the agreed API specification before integrating with other modules.

---

### 4. Acceptance Criteria (Given-When-Then)

#### Scenario 1: Successful Course Creation

**Given**
The college admin is logged into the system.

**When**
The admin enters valid course details and submits the form.

**Then**
The course is created successfully, and a confirmation message is displayed.

---

#### Scenario 2: Duplicate Course Code

**Given**
A course with the same course code already exists.

**When**
The admin submits the course with the existing course code.

**Then**
The system displays an error message stating that the course code already exists.

---

#### Scenario 3: Missing Required Fields

**Given**
The college admin is creating a new course.

**When**
The admin leaves one or more required fields empty and submits the form.

**Then**
The system displays validation messages and does not create the course.
## Conclusion

The V-Model clearly connects each development phase with a corresponding testing phase. Early QA involvement through Agile practices and Shift-Left testing helps identify defects early, reduces development costs, and improves the quality of the Course Management API.