import axios from "axios";

const apiClient = axios.create({
  baseURL: "http://localhost:3000",
  timeout: 5000,
  headers: {
    "Content-Type": "application/json",
  },
});

// REQUEST interceptor → token
apiClient.interceptors.request.use((config) => {
  const token = "mock-hardcoded-token-123";
  config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// RESPONSE interceptor → return only data
apiClient.interceptors.response.use(
  (response) => response.data,
  (error) => {
    return Promise.reject({
      message: error.response?.data?.message || "Request failed",
      statusCode: error.response?.status || 500,
    });
  }
);

export default apiClient;