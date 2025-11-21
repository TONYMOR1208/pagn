# ============================================================
# 🌐 SGPC-FCVT - Rutas principales del backend
# ============================================================

from django.urls import path, include
from rest_framework.routers import DefaultRouter

# ============================
# 🔐 Vistas de autenticación
# ============================
from .Views.auth_views import (
    RegisterView,
    LoginView,
    LogoutView,
    RefreshTokenView,
    ProfileView,
)

from .Views.auth_views import UpdateAvatarView

# ============================
# 🧾 Registro de publicaciones
# ============================
from .Views.PonenciaViewSet import PonenciaViewSet  # ✅ Ponencias
from .Views.ArticuloView import ArticuloRegistroView  # ✅ Artículos
from .Views.CapituloLibroViewSet import CapituloLibroViewSet  # ✅ Capítulos de Libro

# ============================
# 🧭 Búsqueda y banners
# ============================
from .Views.BusquedaGeneralView import BusquedaGeneralView  # ✅ Nueva vista de búsqueda global
from .Views.BannerViewSet import BannerViewSet  # ✅ Gestión de banners institucionales

# ============================
# 📋 Listas desplegables (selects)
# ============================
from .Views.SelectsView import (
    FacultadViewSet,
    ProyectoViewSet,
    PaisViewSet,
    AutorViewSet,
    AreaViewSet,
    SubareaViewSet,
    CiudadViewSet,
    CarreraViewSet,
)

# ============================
# 🧠 Nueva vista: Mis Publicaciones
# ============================
from .Views.PublicacionesUsuarioView import MisPublicacionesView  # ✅ Import corregido


# ======================================================
# 🔹 Router para los endpoints REST principales
# ======================================================
router = DefaultRouter()
router.register(r"facultades", FacultadViewSet, basename="facultad")
router.register(r"carreras", CarreraViewSet, basename="carrera")
router.register(r"proyectos", ProyectoViewSet, basename="proyecto")
router.register(r"paises", PaisViewSet, basename="pais")
router.register(r"ciudades", CiudadViewSet, basename="ciudad")
router.register(r"autores", AutorViewSet, basename="autor")
router.register(r"areas", AreaViewSet, basename="area")
router.register(r"subareas", SubareaViewSet, basename="subarea")
router.register(r"ponencias", PonenciaViewSet, basename="ponencia")
router.register(r"capitulos-libro", CapituloLibroViewSet, basename="capitulo-libro")
router.register(r"banners", BannerViewSet, basename="banner")  # ✅ NUEVO: banners institucionales


# ======================================================
# 🌐 URL Patterns principales
# ======================================================
urlpatterns = [
    # ======================
    # 🔐 Autenticación
    # ======================
    path("auth/register/", RegisterView.as_view(), name="auth-register"),
    path("auth/login/", LoginView.as_view(), name="auth-login"),
    path("auth/logout/", LogoutView.as_view(), name="auth-logout"),
    path("auth/refresh/", RefreshTokenView.as_view(), name="auth-refresh"),
    path("auth/profile/", ProfileView.as_view(), name="auth-profile"),

    # ======================
    # 🧠 Publicaciones del usuario autenticado
    # ======================
    path("auth/mis-publicaciones/", MisPublicacionesView.as_view(), name="mis-publicaciones"),  # ✅ NUEVO

    # ======================
    # 🔍 Búsqueda Global
    # ======================
    path("busqueda/", BusquedaGeneralView.as_view(), name="busqueda-global"),  # ✅ Nueva ruta

    # ======================
    # 🧾 Registro de publicaciones
    # ======================
    path("articulos/registrar/", ArticuloRegistroView.as_view(), name="registrar_articulo"),
    
    
     path("auth/profile/avatar/", UpdateAvatarView.as_view(), name="update-avatar"),

    # ======================
    # 📋 Endpoints de listas desplegables y registros
    # ======================
    path("", include(router.urls)),
]
