import { createRouter, createWebHistory } from 'vue-router';

// 🔹 Vistas principales
import Inicio from '../views/Inicio/Inicio.vue';
import Login from '../views/LoginView/LoginView.vue';
import Register from '../views/RegistroUsuario/RegistroUsuario.vue';
import Home from '../views/HomeView/HomeView.vue';
import Profile from '../views/ProfileView/ProfileView.vue';
import TiposPublicacion from '../views/TiposPublicacion/TiposPublicacion.vue';

// 🔹 Formularios de publicaciones
import PonenciaRegistro from '../views/PonenciaRegistro/PonenciaRegistro.vue';
import ArticuloAltoImpactoForm from '../views/ArticuloAltoImpactoForm/ArticuloAltoImpactoForm.vue';
import ArticuloRegionalForm from '../views/ArticuloRegionalForm/ArticuloRegionalForm.vue';
import LibroForm from '../views/LibroForm/LibroForm.vue';
import CapituloLibroFormf from '../views/CapituloLibroForm/CapituloLibroForm.vue';

// 🔹 Nueva vista de resultados de búsqueda 🔍
import ResultadosBusqueda from '../views/ResultadosBusquedaView/ResultadosBusquedaView.vue';

const routes = [
  { path: '/', redirect: '/inicio' },
  { path: '/inicio', component: Inicio, name: 'Inicio' },
  { path: '/login', component: Login, name: 'Login' },
  { path: '/register', component: Register, name: 'Register' },

  // 🔐 Rutas protegidas
  { path: '/home', component: Home, name: 'Home', meta: { requiresAuth: true } },
  { path: '/profile', component: Profile, name: 'Profile', meta: { requiresAuth: true } },
  { path: '/tipos-publicacion', component: TiposPublicacion, name: 'TiposPublicacion', meta: { requiresAuth: true } },

  // 🧠 Nueva ruta: resultados de búsqueda global
  {
    path: '/resultados-busqueda',
    component: ResultadosBusqueda,
    name: 'ResultadosBusqueda',
    meta: { requiresAuth: true },
  },

  // 📝 Formularios de publicaciones
  { path: '/ponencia/registrar', component: PonenciaRegistro, name: 'PonenciaRegistro', meta: { requiresAuth: true } },
  { path: '/articulo/alto-impacto/registrar', component: ArticuloAltoImpactoForm, name: 'ArticuloAltoImpactoForm', meta: { requiresAuth: true } },
  { path: '/articulo/regional/registrar', component: ArticuloRegionalForm, name: 'ArticuloRegionalForm', meta: { requiresAuth: true } },
  { path: '/libro/registrar', component: LibroForm, name: 'LibroForm', meta: { requiresAuth: true } },
  { path: '/capitulo-libro/registrar', component: CapituloLibroFormf, name: 'CapituloLibroForm', meta: { requiresAuth: true } },

  // 🔸 Ruta comodín
  { path: '/:pathMatch(.*)*', redirect: '/inicio' },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

// ✅ Protección global de rutas
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('access_token');

  // 1️⃣ Rutas privadas requieren autenticación
  if (to.meta.requiresAuth && !token) {
    next('/login');
  }
  // 2️⃣ Bloquear acceso a login/register/inicio si ya hay sesión activa
  else if ((to.path === '/inicio' || to.path === '/login' || to.path === '/register') && token) {
    next('/home');
  }
  // 3️⃣ Permitir el resto
  else {
    next();
  }
});

export default router;
