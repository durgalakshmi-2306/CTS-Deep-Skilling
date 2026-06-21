const loading =
    document.getElementById("loading");

const notificationList =
    document.getElementById("notification-list");

/* Step 58 - Request Interceptor */

axios.interceptors.request.use(config => {

    console.log(
        `API call started: ${config.url}`
    );

    return config;

});

/* Step 56 - Axios Version of apiFetch */

async function apiFetch(url) {

    const response =
        await axios.get(url);

    return response.data;
}

/*
========================================
FETCH vs AXIOS

1. Fetch requires response.json()
   Axios parses JSON automatically.

2. Fetch does not throw for 404/500.
   Axios throws automatically.

3. Fetch is built into browsers.
   Axios is an external library
   with interceptors and timeout support.
========================================
*/

/* Render Posts */

function renderPosts(posts) {

    notificationList.innerHTML = "";

    posts.forEach(post => {

        const card =
            document.createElement("div");

        card.className =
            "notification-card";

        card.innerHTML = `
            <h3>${post.title}</h3>
            <p>${post.body}</p>
        `;

        notificationList.appendChild(card);
    });

}

/* Step 57 */

async function loadUserPosts() {

    try {

        loading.style.display = "block";

        const response =
            await axios.get(
                "https://jsonplaceholder.typicode.com/posts",
                {
                    params: {
                        userId: 1
                    }
                }
            );

        renderPosts(response.data);

    } catch (error) {

        notificationList.innerHTML =
            "<p>Error loading posts.</p>";

    } finally {

        loading.style.display = "none";

    }

}

loadUserPosts();