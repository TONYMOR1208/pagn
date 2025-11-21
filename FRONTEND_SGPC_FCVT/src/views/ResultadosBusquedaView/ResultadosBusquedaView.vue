<template>
  <div class="resultados-premium-container">
    <Navbar />

    <!-- ======================================================
         ENCABEZADO
    ====================================================== -->
    <header class="header-busqueda">
      <h2 class="titulo-principal">
        Resultados para: <span>"{{ query }}"</span>
      </h2>

      <div class="stats-header">
        <div class="stat-box">
          <h4>{{ totalResultados }}</h4>
          <p>Resultados totales</p>
        </div>

        <div class="stat-box" v-if="resultados.usuarios.length">
          <h4>{{ resultados.usuarios.length }}</h4>
          <p>Usuarios</p>
        </div>

        <div class="stat-box" v-if="resultados.autores.length">
          <h4>{{ resultados.autores.length }}</h4>
          <p>Autores</p>
        </div>

        <div class="stat-box" v-if="resultados.proyectos.length">
          <h4>{{ resultados.proyectos.length }}</h4>
          <p>Proyectos</p>
        </div>

        <div class="stat-box" v-if="resultados.publicaciones.length">
          <h4>{{ resultados.publicaciones.length }}</h4>
          <p>Publicaciones</p>
        </div>
      </div>
    </header>

    <!-- ======================================================
         TABS
    ====================================================== -->
    <div class="tabs-container">
      <button
        v-for="tab in tabs"
        :key="tab.value"
        :class="['tab-btn', { active: currentTab === tab.value }]"
        @click="currentTab = tab.value"
      >
        {{ tab.label }}
      </button>
    </div>

    <!-- ======================================================
         PERFIL UNIFICADO
    ====================================================== -->
    <section v-if="perfil" class="perfil-section fadeUp">
      <div class="perfil-card-premium">
        <div class="perfil-avatar-box">
          <img
            v-if="perfil.avatar_url"
            :src="perfil.avatar_url"
            class="avatar-perfil"
          />
          <div v-else class="avatar-text-perfil">
            {{ perfil.nombre_completo.charAt(0) }}
          </div>
        </div>

        <div class="perfil-info">
          <h2 class="perfil-nombre">{{ perfil.nombre_completo }}</h2>

          <p v-if="perfil.email"><b>Email:</b> {{ perfil.email }}</p>
          <p v-if="perfil.correo"><b>Correo:</b> {{ perfil.correo }}</p>

          <div class="perfil-badges">
            <span v-if="perfil.facultad" class="badge badge-fac">{{ perfil.facultad }}</span>
            <span v-if="perfil.carrera" class="badge badge-car">{{ perfil.carrera }}</span>
          </div>
        </div>
      </div>
    </section>

    <!-- ======================================================
         PUBLICACIONES DEL AUTOR
    ====================================================== -->
    <section v-if="publicacionesAutor.length">
      <h3 class="section-title-premium">Publicaciones del Autor</h3>

      <div class="grid-premium">
        <div
          v-for="pub in publicacionesAutor"
          :key="pub.id"
          class="card-premium fadeUp"
        >
          <div class="card-header">
            <span class="badge badge-tipo">{{ pub.tipo }}</span>
          </div>

          <h4 class="card-title">{{ pub.proyecto }}</h4>
          <p class="card-meta">
            {{ pub.autor }} • {{ pub.fecha_publicacion || "Sin fecha" }}
          </p>
        </div>
      </div>
    </section>

    <!-- ======================================================
         LISTADO COMPLETO
    ====================================================== -->
    <section class="fadeUp">

      <!-- Usuarios -->
      <div v-if="currentTab === 'usuarios'">
        <h3 class="section-title-premium">Usuarios</h3>

        <div class="grid-premium">
          <div v-for="u in resultados.usuarios" :key="u.id" class="card-premium">

            <div class="card-avatar-box">
              <img v-if="u.avatar_url" :src="u.avatar_url" class="card-avatar" />
              <div v-else class="card-avatar-text">{{ u.nombres.charAt(0) }}</div>
            </div>

            <h4 class="card-title">{{ u.nombres }} {{ u.apellidos }}</h4>
            <p class="card-meta">{{ u.email }}</p>

            <div class="card-badges">
              <span class="badge badge-fac">{{ u.facultad }}</span>
              <span class="badge badge-car">{{ u.carrera }}</span>
            </div>

          </div>
        </div>
      </div>

      <!-- Autores -->
      <div v-if="currentTab === 'autores'">
        <h3 class="section-title-premium">Autores</h3>
        <div class="grid-premium">
          <div v-for="a in resultados.autores" :key="a.id" class="card-premium">
            <h4 class="card-title">{{ a.nombre_completo }}</h4>
            <p class="card-meta">{{ a.correo }}</p>
          </div>
        </div>
      </div>

      <!-- Proyectos -->
      <div v-if="currentTab === 'proyectos'">
        <h3 class="section-title-premium">Proyectos</h3>

        <div class="grid-premium">
          <div v-for="p in resultados.proyectos" :key="p.id" class="card-premium">
            <h4 class="card-title">{{ p.nombre }}</h4>
            <p class="card-desc">{{ p.descripcion }}</p>

            <div class="card-badges">
              <span class="badge badge-car">{{ p.carrera }}</span>
              <span class="badge badge-fac">{{ p.facultad }}</span>
            </div>

          </div>
        </div>
      </div>

      <!-- Publicaciones -->
      <div v-if="currentTab === 'publicaciones'">
        <h3 class="section-title-premium">Publicaciones</h3>

        <div class="grid-premium">
          <div v-for="pub in resultados.publicaciones" :key="pub.id" class="card-premium">

            <div class="card-header">
              <span class="badge badge-tipo">{{ pub.tipo }}</span>
            </div>

            <h4 class="card-title">{{ pub.proyecto }}</h4>
            <p class="card-meta">
              {{ pub.autor }} • {{ pub.fecha_publicacion }}
            </p>

          </div>
        </div>
      </div>

      <p v-if="!totalResultados" class="no-resultados-premium">
        No se encontraron coincidencias.
      </p>
    </section>

  </div>
</template>

<script setup>
import { ref, onMounted, computed, watch } from "vue";
import { useRoute } from "vue-router";
import api from "../../api/axios";
import { useSearchStore } from "../../stores/searchStore";

const route = useRoute();
const searchStore = useSearchStore();

/* ============================================================
   QUERY (reactivo y sincronizado con el store)
============================================================ */
const query = computed(() => searchStore.query);

/* ============================================================
   RESULTADOS (reactivo desde store)
============================================================ */
const resultados = ref(searchStore.resultados);

/* Tabs */
const tabs = [
  { label: "Usuarios", value: "usuarios" },
  { label: "Autores", value: "autores" },
  { label: "Proyectos", value: "proyectos" },
  { label: "Publicaciones", value: "publicaciones" }
];

const currentTab = ref("usuarios");

const perfil = ref(null);
const publicacionesAutor = ref([]);

/* ============================================================
   FUNCIÓN PARA REARMAR PERFIL + PUBLICACIONES
============================================================ */
function procesarPerfil() {
  perfil.value = null;
  publicacionesAutor.value = [];

  const usuario = resultados.value.usuarios[0] || null;
  const autor = resultados.value.autores[0] || null;

  const userFull = usuario
    ? `${usuario.nombres} ${usuario.apellidos}`.toLowerCase()
    : "";

  const autorFull = autor?.nombre_completo?.toLowerCase() || "";

  const esMismaPersona =
    usuario &&
    autor &&
    (usuario.email === autor.correo ||
      autorFull.includes(userFull) ||
      userFull.includes(autorFull));

  if (esMismaPersona) {
    perfil.value = {
      nombre_completo: autor.nombre_completo,
      email: usuario.email,
      facultad: usuario.facultad,
      carrera: usuario.carrera,
      avatar_url: usuario.avatar_url
    };
  } else if (usuario) {
    perfil.value = {
      nombre_completo: `${usuario.nombres} ${usuario.apellidos}`,
      email: usuario.email,
      facultad: usuario.facultad,
      carrera: usuario.carrera,
      avatar_url: usuario.avatar_url
    };
  } else if (autor) {
    perfil.value = autor;
  }

  if (perfil.value) {
    publicacionesAutor.value = resultados.value.publicaciones.filter((pub) =>
      pub.autor.toLowerCase().includes(perfil.value.nombre_completo.toLowerCase())
    );
  }
}

/* ============================================================
   CARGA INICIAL
============================================================ */
onMounted(async () => {
  const initialQuery = route.query.q;

  if (initialQuery) {
    searchStore.setQuery(initialQuery);

    const res = await api.get(`/busqueda/?q=${initialQuery}`);
    searchStore.setResultados(res.data);

    resultados.value = res.data;
    procesarPerfil();
  }
});

/* ============================================================
   WATCH: ACTUALIZAR EN TIEMPO REAL DESDE NAVBAR
============================================================ */
watch(
  () => searchStore.query,
  async (newQuery) => {
    if (!newQuery || newQuery.trim().length < 2) return;

    const res = await api.get(`/busqueda/?q=${newQuery}`);
    searchStore.setResultados(res.data);

    resultados.value = res.data;

    procesarPerfil();
  }
);

/* ============================================================
   TOTAL
============================================================ */
const totalResultados = computed(() =>
  resultados.value.usuarios.length +
  resultados.value.autores.length +
  resultados.value.proyectos.length +
  resultados.value.publicaciones.length
);

</script>

<style scoped>
/* ============================================================
   CONTENEDOR GENERAL
============================================================ */
.resultados-premium-container {
  padding: 2rem 6%;
  font-family: "Inter", sans-serif;
  animation: fadeIn 0.4s ease;
}

/* ============================================================
   ENCABEZADO PRINCIPAL
============================================================ */
.header-busqueda {
  text-align: center;
  margin-top: 1.5rem;
  margin-bottom: 2.5rem;
}

.titulo-principal {
  font-size: 1.8rem;
  font-weight: 700;
  color: #1e293b;
}

.titulo-principal span {
  color: #2563eb;
}

/* PANEL DE ESTADÍSTICAS */
.stats-header {
  margin-top: 1rem;
  display: flex;
  justify-content: center;
  gap: 1.3rem;
  flex-wrap: wrap;
}

.stat-box {
  background: white;
  border-radius: 14px;
  padding: 1rem 1.4rem;
  box-shadow: 0 6px 20px rgba(0,0,0,0.08);
  border: 1px solid rgba(226,232,240,0.9);
  text-align: center;
  width: 120px;
  transition: 0.25s ease;
}

.stat-box:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 24px rgba(37,99,235,0.18);
}

.stat-box h4 {
  font-size: 1.4rem;
  color: #1e40af;
  margin: 0;
}

.stat-box p {
  margin: 0;
  font-size: 0.8rem;
  color: #475569;
}

/* ============================================================
   TABS DE NAVEGACIÓN
============================================================ */
.tabs-container {
  display: flex;
  justify-content: center;
  gap: 1rem;
  margin-bottom: 2rem;
}

.tab-btn {
  padding: 10px 20px;
  border-radius: 20px;
  border: 1px solid rgba(200,207,224,0.8);
  background: white;
  font-size: 0.95rem;
  font-weight: 600;
  cursor: pointer;
  color: #475569;
  transition: 0.25s ease;
}

.tab-btn:hover {
  background: #eff6ff;
  color: #1d4ed8;
  border-color: #2563eb;
}

.tab-btn.active {
  background: #2563eb;
  color: white;
  border-color: #1e40af;
}

/* ============================================================
   PERFIL UNIFICADO (USUARIO/AUTOR)
============================================================ */
.perfil-section {
  margin-bottom: 2.5rem;
}

.perfil-card-premium {
  display: flex;
  gap: 24px;
  padding: 2rem;
  background: rgba(255,255,255,0.97);
  backdrop-filter: blur(10px);
  border-radius: 20px;
  box-shadow: 0 10px 26px rgba(0,0,0,0.12);
  border: 1px solid rgba(226,232,240,0.9);
  animation: fadeUp 0.4s ease;
}

.perfil-avatar-box {
  min-width: 130px;
}

.avatar-perfil {
  width: 130px;
  height: 130px;
  border-radius: 16px;
  object-fit: cover;
  box-shadow: 0 4px 12px rgba(0,0,0,0.18);
}

.avatar-text-perfil {
  width: 130px;
  height: 130px;
  border-radius: 16px;
  background: linear-gradient(135deg, #2563eb, #1e40af);
  display: grid;
  place-items: center;
  font-size: 3rem;
  font-weight: 700;
  color: white;
}

.perfil-nombre {
  font-size: 1.7rem;
  color: #1e293b;
  font-weight: 700;
  margin-bottom: 0.5rem;
}

.perfil-info p {
  margin: 4px 0;
  color: #334155;
  font-size: 0.95rem;
}

.perfil-badges {
  margin-top: 0.8rem;
  display: flex;
  gap: 10px;
}

/* ============================================================
   BADGES INSTITUCIONALES
============================================================ */
.badge {
  padding: 6px 12px;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 600;
  display: inline-block;
}

.badge-fac {
  background: #e0f2fe;
  color: #0369a1;
}

.badge-car {
  background: #fef3c7;
  color: #b45309;
}

.badge-tipo {
  background: #dbeafe;
  color: #1e40af;
}

/* ============================================================
   SECCIONES
============================================================ */
.section-title-premium {
  font-size: 1.3rem;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 1.2rem;
}

/* ============================================================
   GRID DE RESULTADOS
============================================================ */
.grid-premium {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(270px, 1fr));
  gap: 22px;
}

/* ============================================================
   TARJETAS PREMIUM
============================================================ */
.card-premium {
  padding: 1.6rem;
  background: white;
  border-radius: 16px;
  box-shadow: 0 6px 22px rgba(0,0,0,0.10);
  border: 1px solid rgba(226,232,240,0.9);
  transition: 0.28s ease;
  position: relative;
}

.card-premium:hover {
  transform: translateY(-6px);
  box-shadow: 0 14px 30px rgba(37,99,235,0.20);
}

.card-header {
  margin-bottom: 0.8rem;
}

.card-title {
  font-size: 1rem;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 6px;
}

.card-meta {
  font-size: 0.82rem;
  color: #64748b;
}

.card-desc {
  font-size: 0.9rem;
  color: #475569;
  margin-bottom: 10px;
}

.card-avatar-box {
  margin-bottom: 10px;
}

.card-avatar {
  width: 55px;
  height: 55px;
  border-radius: 12px;
  object-fit: cover;
  box-shadow: 0 3px 10px rgba(0,0,0,0.12);
}

.card-avatar-text {
  width: 55px;
  height: 55px;
  border-radius: 12px;
  background: linear-gradient(135deg, #2563eb, #1e40af);
  display: grid;
  place-items: center;
  color: white;
  font-weight: 700;
  font-size: 1.1rem;
}

/* Badge en tarjetas */
.card-badges {
  margin-top: 0.6rem;
  display: flex;
  gap: 6px;
}

/* ============================================================
   MENSAJE SIN RESULTADOS
============================================================ */
.no-resultados-premium {
  text-align: center;
  margin-top: 3rem;
  font-size: 0.95rem;
  color: #64748b;
}

/* ============================================================
   ANIMACIONES PREMIUM
============================================================ */
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.fadeUp {
  animation: fadeUpAnim 0.4s ease;
}

@keyframes fadeUpAnim {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

/* ============================================================
   RESPONSIVE
============================================================ */

@media (max-width: 768px) {
  .perfil-card-premium {
    flex-direction: column;
    text-align: center;
    align-items: center;
  }

  .perfil-badges {
    justify-content: center;
  }

  .stats-header {
    gap: 0.8rem;
  }
}
</style>