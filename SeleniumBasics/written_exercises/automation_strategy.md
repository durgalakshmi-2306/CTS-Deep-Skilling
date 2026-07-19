## Task 1: Automation Decision and Test Case Selection

### 1. Criteria for Deciding Whether to Automate

#### 1. Repetitive Test Cases

Tests that are executed frequently should be automated because automation saves time and reduces manual effort.

**Application to the Scenario:**
The `POST /api/courses` endpoint is tested after every update, so it is a good candidate for automation.

---

#### 2. Regression Testing

Regression tests verify that existing functionality still works after code changes.

**Application to the Scenario:**
The API should always return **201 Created** for valid course creation, making it suitable for automation.

---

#### 3. Stable Functionality

Features that do not change frequently are ideal for automation.

**Application to the Scenario:**
The course creation endpoint is a core feature and is expected to remain stable.

---

#### 4. Data-Driven Testing

Tests that require multiple input values are good candidates for automation.

**Application to the Scenario:**
Different combinations of course names, course codes, and credits can be tested automatically using multiple datasets.

---

#### 5. High-Risk Functionality

Critical business functions should be automated because failures have a high impact.

**Application to the Scenario:**
Creating a course is an important feature because students cannot enroll unless courses are created successfully.

---

## 2. Automate or Manual?

| Test Case | Decision | Justification |
|-----------|----------|---------------|
| (a) Regression test for all CRUD endpoints after every code change | **Automate** | It is repetitive and executed after every build. |
| (b) Exploratory testing of a new search feature | **Manual** | Human observation and creativity are required. |
| (c) Performance test: 100 concurrent users calling GET /api/courses/ | **Automate** | Performance testing tools can execute repeated load tests efficiently. |
| (d) UI test for the login form | **Automate** | Login functionality is stable and tested in every release. |
| (e) Verify the API documentation (Swagger) is accurate | **Manual** | Documentation needs human review for correctness and readability. |
| (f) Smoke test: verify the API is reachable after deployment | **Automate** | It is a quick health check that should run after every deployment. |

---

## 3. Test Automation ROI

### Definition

Test Automation ROI (Return on Investment) measures whether the time and effort spent creating automated tests are worthwhile compared to repeated manual testing.

### Given

- Time to automate one regression test = **4 hours**
- Manual execution time = **30 minutes = 0.5 hours**

### Calculation

```
Number of runs = Automation Time ÷ Manual Execution Time

= 4 ÷ 0.5

= 8 runs
```

### Result

After **8 runs**, the automation has recovered the initial development time and begins saving effort.

After the **10th run**, assume a **20% maintenance overhead** for updating or maintaining the automation script. Even with this maintenance effort, automation remains more efficient than repeated manual testing over time.

---

## 4. Flaky Test

### Definition

A flaky test is a test that sometimes passes and sometimes fails without any changes to the application.

### Example

A Selenium test tries to click the **Submit** button before the page has fully loaded. Sometimes it passes, and sometimes it fails because the element is not yet available.

### Strategies to Prevent Flaky Tests

1. Use **Explicit Waits** instead of fixed delays.
2. Use stable and unique element locators such as **ID** or **Name** instead of fragile XPath expressions.
3. Keep the test environment and test data consistent to avoid random failures.

---

## Conclusion

Automation should focus on repetitive, stable, regression, data-driven, and high-risk test cases. Selecting the right tests, understanding automation ROI, and preventing flaky tests help build a reliable and maintainable automation framework.

## Task 2: Compare Automation Framework Types

### 1. Linear Framework

**Description:**
The Linear Framework is the simplest automation framework where test scripts are written and executed sequentially. Each test case is independent, and there is little or no code reuse.

**Advantage:**
Easy to develop and understand.

**Disadvantage:**
Difficult to maintain as the project grows because of code duplication.

**Example:**
Suitable for automating a simple login test in the Course Management System.

---

### 2. Modular Framework

**Description:**
The Modular Framework divides the application into separate modules. Each module has its own reusable test script, making maintenance easier.

**Advantage:**
Promotes code reuse and easier maintenance.

**Disadvantage:**
Requires good planning to divide the application into modules.

**Example:**
Create separate modules for Login, Course Management, Student Management, and Enrollment.

---

### 3. Data-Driven Framework

**Description:**
The Data-Driven Framework separates test data from test scripts. Different input values are stored in external files such as Excel, CSV, or JSON.

**Advantage:**
The same script can test many input combinations.

**Disadvantage:**
Managing external data files increases complexity.

**Example:**
Test the login page using 50 different username and password combinations stored in an Excel file.

---

### 4. Keyword-Driven Framework

**Description:**
The Keyword-Driven Framework uses keywords such as Click, EnterText, Login, and Submit to define test steps. Non-technical users can create test cases using these keywords.

**Advantage:**
Easy for non-technical team members to understand and use.

**Disadvantage:**
Initial framework setup is more complex.

**Example:**
Business analysts create test cases using keywords without writing Selenium code.

---

### 5. Hybrid Framework

**Description:**
The Hybrid Framework combines features of Modular, Data-Driven, and Keyword-Driven frameworks. It is the most widely used framework in real projects.

**Advantage:**
Highly flexible, reusable, and scalable.

**Disadvantage:**
More complex to design and maintain.

**Example:**
Use Page Object Model for reusable modules, Excel for test data, and keywords for common actions in the Course Management System.

---

## 2. Recommended Framework

### Scenario

The team needs to:
- Test login with 50 different username/password combinations.
- Reuse login steps across 20 test cases.
- Support both technical and non-technical team members.

### Recommendation

I recommend a **Hybrid Framework** that combines:

- **Modular Framework** for reusable login and navigation modules.
- **Data-Driven Framework** for testing 50 different login credentials.
- **Keyword-Driven Framework** so non-technical team members can create or understand test cases using keywords.

This combination provides flexibility, code reuse, easier maintenance, and support for both technical and non-technical users.

---

## 3. Hybrid Framework Folder Structure

```text
CourseManagementAutomation/
│
├── config/
│   └── config.py
│
├── test_data/
│   ├── login_data.xlsx
│   └── course_data.xlsx
│
├── page_objects/
│   ├── login_page.py
│   ├── dashboard_page.py
│   └── course_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_courses.py
│   └── test_enrollment.py
│
├── utilities/
│   ├── driver_factory.py
│   ├── excel_reader.py
│   └── logger.py
│
├── reports/
│
├── screenshots/
│
└── requirements.txt
```

### Folder Description

- **config/** – Stores configuration files such as URLs and browser settings.
- **test_data/** – Stores Excel, CSV, or JSON files containing test data.
- **page_objects/** – Contains Page Object Model classes for different web pages.
- **tests/** – Contains Selenium test scripts.
- **utilities/** – Contains reusable helper methods such as WebDriver setup and Excel readers.
- **reports/** – Stores generated test execution reports.
- **screenshots/** – Stores screenshots captured during test failures.

---

## Conclusion

Each automation framework has its own strengths and limitations. For the Course Management System, a **Hybrid Framework** is the best choice because it combines reusability, data-driven testing, and keyword-based testing, making the automation suite flexible, maintainable, and suitable for both technical and non-technical team members.