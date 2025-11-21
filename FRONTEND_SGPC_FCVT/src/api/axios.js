import axios from "axios";
import router from "../router"; // ✅ Asegúrate de importar tu router

const api = axios.create({
  baseURL: "http://localhost:8000/api",
  headers: { "Content-Type": "application/json" },
});

// ✅ Agregar Access Token a todas las solicitudes
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("access_token");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

let isRefreshing = false;

// ✅ Interceptor de respuesta
api.interceptors.response.use(
  (response) => response,

  async (error) => {
    const originalRequest = error.config;

    // ✅ Detectar 401 (token expirado)
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      const refresh = localStorage.getItem("refresh_token");

      // ❌ No hay refresh token → sesión expirada totalmente
      if (!refresh) {
        localStorage.clear();
        router.push("/login");
        return Promise.reject(error);
      }

      // ✅ Intentar refrescar el token
      if (!isRefreshing) {
        isRefreshing = true;

        try {
          const res = await api.post("/auth/refresh/", { refresh });

          const newAccess = res.data.access;
          localStorage.setItem("access_token", newAccess);

          isRefreshing = false;

          // ✅ Repetimos la petición original con el nuevo token
          originalRequest.headers.Authorization = `Bearer ${newAccess}`;
          return api(originalRequest);
        } catch (err) {
          isRefreshing = false;

          // ❌ Refresh token inválido → cerrar sesión automáticamente
          localStorage.clear();
          router.push("/login");

          return Promise.reject(err);
        }
      }
    }

    return Promise.reject(error);
  }
);

export default api;
