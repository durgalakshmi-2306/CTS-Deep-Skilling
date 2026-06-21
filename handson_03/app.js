import { courses } from "./data.js";

const courseGrid = document.querySelector(".course-grid");
const totalCreditsElement = document.getElementById("total-credits");
const searchInput = document.getElementById("search-courses");
const sortButton = document.getElementById("sort-btn");
const selectedCourse = document.getElementById("selected-course");

let displayedCourses = [...courses];

/* Render Function */
function renderCourses(courseList) {

    courseGrid.innerHTML = "";

    courseList.forEach(course => {

        const article = document.createElement("article");

        article.className = "course-card";

        article.dataset.id = course.id;

        article.innerHTML = `
            <h3>${course.name}</h3>
            <p>Code: ${course.code}</p>
            <p>Credits: ${course.credits}</p>
        `;

        courseGrid.appendChild(article);
    });

    const totalCredits = courseList.reduce(
        (sum, course) => sum + course.credits,
        0
    );

    totalCreditsElement.textContent =
        `Total Credits Enrolled: ${totalCredits}`;
}

/* Initial Render */
renderCourses(displayedCourses);

/* Search */
searchInput.addEventListener("input", (event) => {

    const searchText =
        event.target.value.toLowerCase();

    const filteredCourses =
        courses.filter(course =>
            course.name.toLowerCase().includes(searchText)
        );

    displayedCourses = filteredCourses;

    renderCourses(displayedCourses);
});

/* Sort by Credits */
sortButton.addEventListener("click", () => {

    displayedCourses.sort(
        (a, b) => b.credits - a.credits
    );

    renderCourses(displayedCourses);
});

/* Event Delegation */
courseGrid.addEventListener("click", (event) => {

    const card =
        event.target.closest(".course-card");

    if (!card) return;

    const courseId =
        Number(card.dataset.id);

    const selected =
        courses.find(course =>
            course.id === courseId
        );

    selectedCourse.innerHTML = `
        <h3>${selected.name}</h3>
        <p>Grade: ${selected.grade}</p>
    `;
});