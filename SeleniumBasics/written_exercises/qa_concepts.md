# QA Concepts, Functional Testing & Defect Lifecycle

## Task 1: Testing Types for Course Management API

### 1. Unit Testing

Description:
Unit testing verifies a single function independently.

Example:
Function: create_course()

Input:
course_name = "Python Basics"
course_code = "PY101"
credits = 3

Expected Result:
The function creates the course successfully and returns the course details.

Classification:
Functional Testing


### 2. Integration Testing

Description:
Integration testing checks whether different components work together.

Example:
Send a POST request to /api/courses and verify the data is stored in the database.

Expected Result:
The API returns status code 201 Created and the course is stored successfully.

Classification:
Functional Testing


### 3. System Testing

Description:
System testing verifies the complete application workflow.

Example:
1. Create a course using POST API.
2. Retrieve all courses using GET API.
3. Verify the newly added course appears in the course list.

Expected Result:
The complete flow works correctly without errors.

Classification:
Functional Testing


### 4. User Acceptance Testing (UAT)

Description:
User Acceptance Testing checks whether the application meets the user's requirements.

Example:
A college administrator logs in, creates a new course, and verifies it appears in the course list.

Expected Result:
The administrator can successfully create and view the course.

Classification:
Functional Testing


## Functional vs Non-Functional Testing

Functional Testing:
Checks whether the application performs the required functions correctly.

Examples:
- Create Course
- Update Course
- Delete Course
- View Courses

Non-Functional Testing Example:

Performance Testing

Scenario:
Send 1000 requests simultaneously to POST /api/courses.

Expected Result:
- API responds within 2 seconds.
- Server remains stable.
- No crashes occur.


## Black-Box Testing vs White-Box Testing

Black-Box Testing:
- Tester does not know the internal code.
- Tests functionality using inputs and outputs.
- Usually performed by QA Testers.

White-Box Testing:
- Tester knows the source code.
- Tests internal logic and code coverage.
- Usually performed by Developers.


## Formal Test Cases for POST /api/courses/

| Test Case ID | Description | Preconditions | Test Steps | Expected Result | Actual Result | Pass/Fail |
|--------------|-------------|---------------|------------|-----------------|---------------|-----------|
| TC001 | Create course with valid data | API server is running | Send POST request with valid course details | Course created successfully (201 Created) | | |
| TC002 | Create course with missing course name | API server is running | Send POST request without course_name | 400 Bad Request with validation error | | |
| TC003 | Create duplicate course | Course already exists | Send POST request with existing course code | Duplicate course is rejected with an error message | | |

# Task 2: Defect Lifecycle & Severity Classification

## 1. Defect Lifecycle

New
↓
Assigned
↓
Open
↓
Fixed
↓
Retest
↓
Verified
↓
Closed

### Rejected Path
A defect is marked as Rejected if it is not a valid issue, cannot be reproduced, is a duplicate, or works as expected.

### Deferred Path
A defect is marked as Deferred if it is valid but will be fixed in a future release due to low priority or time constraints.

---

## 2. Severity and Priority Classification

### (a) POST /api/courses returns 500 Internal Server Error for all requests

Severity: Critical

Priority: P1

Justification:
The main functionality of the API is completely unavailable. Users cannot create courses, so it must be fixed immediately.

### (b) Course names longer than 150 characters are silently truncated

Severity: Medium

Priority: P3

Justification:
The application still works, but data is lost without informing the user.

### (c) The /docs Swagger page has a typo

Severity: Low

Priority: P4

Justification:
It is only a documentation issue and does not affect application functionality.

### (d) Login with correct credentials occasionally returns 401

Severity: High

Priority: P1

Justification:
Users may not be able to log in even with correct credentials. Since the issue is intermittent, it should be fixed urgently.

---

## 3. Defect Report

Defect ID: DEF-001

Title:
POST /api/courses returns 500 Internal Server Error

Environment:
Windows 11, Google Chrome (Latest), Course Management API (Localhost)

Build Version:
Version 1.0

Severity:
Critical

Priority:
P1

Steps to Reproduce:
1. Start the Course Management API.
2. Open Postman.
3. Send a POST request to `/api/courses` with valid course details.
4. Click Send.

Expected Result:
The course should be created successfully and return status code 201.

Actual Result:
The API returns 500 Internal Server Error.

Attachments:
Screenshot of 500 Internal Server Error.

---

## 4. Difference Between Severity and Priority

| Severity | Priority |
|----------|----------|
| Measures how serious a defect is. | Measures how urgently the defect should be fixed. |
| Decided mainly by QA. | Decided mainly by the Project Manager/Product Owner. |

### Example

A crash in a rarely used report-generation feature has **High Severity** because it causes the feature to fail completely. However, if very few users depend on that feature and there is a more critical release in progress, it may be assigned **Low Priority** and scheduled for a later fix.
