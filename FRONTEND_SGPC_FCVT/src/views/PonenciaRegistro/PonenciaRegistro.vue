<template>
  <div class="registro-container">
    <Navbar />

    <div class="card">
      <h2 class="title">Registro de Ponencia</h2>

      <form @submit.prevent="registrarPonencia" class="form-ponencia">
        <!-- 🧩 DATOS GENERALES -->
        <DatosGenerales v-model="formDatos" />

        <!-- 🧠 Área -->
        <div class="input-group">
          <label for="area">Área de Conocimiento *</label>
          <select v-model="form.area" id="area" required @change="cargarSubareas">
            <option disabled value="">Seleccione un área</option>
            <option v-for="a in areas" :key="a.id" :value="a.id">{{ a.nombre }}</option>
          </select>
        </div>

        <!-- 🧩 Subárea -->
        <div class="input-group">
          <label for="subarea">Subárea *</label>
          <select v-model="form.subarea" id="subarea" required>
            <option disabled value="">Seleccione una subárea</option>
            <option v-for="s in subareas" :key="s.id" :value="s.id">{{ s.nombre }}</option>
          </select>
        </div>

        <!-- 📅 Fecha -->
        <div class="input-group">
          <label for="fecha">Fecha de publicación *</label>
          <input type="date" v-model="form.fecha_publicacion" id="fecha" required />
        </div>

        <!-- 🎤 Evento -->
        <div class="input-group">
          <label for="nombre_evento">Nombre del Evento *</label>
          <input
            type="text"
            id="nombre_evento"
            v-model="form.nombre_evento"
            placeholder="Ingrese el nombre del evento"
            required
          />
        </div>

        <!-- 🧾 Nombre ponencia -->
        <div class="input-group">
          <label for="nombre_ponencia">Nombre de la Ponencia *</label>
          <input
            type="text"
            v-model="form.nombre_ponencia"
            id="nombre_ponencia"
            placeholder="Título completo de la ponencia"
            required
          />
        </div>

        <!-- 📘 Código ISSN/ISBN -->
        <div class="input-group">
          <label for="codigo">Código ISSN / ISBN</label>
          <input type="text" v-model="form.codigo_issn_isbn" id="codigo" placeholder="Opcional" />
        </div>

        <!-- 👥 Autores -->
        <div class="input-group">
          <label>Autores *</label>
          <button type="button" class="btn-agregar-autor" @click="abrirModalAutores">
            Seleccionar Autor(es)
          </button>

          <div v-for="(autor, index) in form.autores" :key="index" class="autor-chip">
            <span>{{ autor.nombre_completo }} - {{ autor.tipo_participacion }}</span>
            <button type="button" @click="eliminarAutor(index)">✖</button>
          </div>
        </div>

        <button type="submit" class="btn-submit" :disabled="loading">
          {{ loading ? "Registrando..." : "Registrar Ponencia" }}
        </button>

        <transition name="fade">
          <p v-if="successMessage" class="success">{{ successMessage }}</p>
        </transition>
        <transition name="fade">
          <p v-if="errorMessage" class="error">{{ errorMessage }}</p>
        </transition>
      </form>
    </div>

    <!-- ================= MODAL AUTORES ================= -->
    <div v-if="mostrarModalAutores" class="modal-overlay" @click.self="cerrarModalAutores">
      <div class="modal-content">
        <h3>Seleccionar Autor</h3>
        <input
          type="text"
          v-model="busquedaAutor"
          placeholder="Buscar autor..."
          class="input-busqueda"
        />
        <div class="lista-autores">
          <div
            v-for="a in autoresFiltrados"
            :key="a.id"
            class="autor-item"
            @click="seleccionarAutor(a)"
          >
            {{ a.nombre }} {{ a.apellido }} ({{ a.identificacion }})
          </div>
        </div>
        <div class="modal-actions">
          <button class="btn-agregar-autor" @click="abrirModalNuevoAutor">Agregar Autor</button>
          <button class="btn-cerrar-modal" @click="cerrarModalAutores">Cerrar</button>
        </div>
      </div>
    </div>

    <!-- MODAL NUEVO AUTOR -->
    <div v-if="mostrarModalNuevoAutor" class="modal-overlay" @click.self="cerrarModalNuevoAutor">
      <div class="modal-content">
        <h3>Agregar Nuevo Autor</h3>
        <div class="input-group">
          <label>Identificación *</label>
          <input v-model="nuevoAutor.identificacion" />
        </div>
        <div class="input-group">
          <label>Nombre *</label>
          <input v-model="nuevoAutor.nombre" />
        </div>
        <div class="input-group">
          <label>Apellido *</label>
          <input v-model="nuevoAutor.apellido" />
        </div>
        <div class="input-group">
          <label>Correo *</label>
          <input type="email" v-model="nuevoAutor.correo" />
        </div>

        <div class="modal-actions">
          <button class="btn-guardar-proyecto" @click="guardarNuevoAutor">Guardar</button>
          <button class="btn-cerrar-modal cancel" @click="cerrarModalNuevoAutor">Cancelar</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
import api from "../../api/axios";

import DatosGenerales from "../../components/forms/DatosGenerales.vue";

// ====================== FORMULARIO ======================
const formDatos = ref({});
const form = ref({
  area: "",
  subarea: "",
  fecha_publicacion: "",
  nombre_evento: "",
  nombre_ponencia: "",
  codigo_issn_isbn: "",
  autores: [],
});

const areas = ref([]);
const subareas = ref([]);
const autores = ref([]);
const successMessage = ref("");
const errorMessage = ref("");
const loading = ref(false);

// ====================== AUTORES ======================
const mostrarModalAutores = ref(false);
const mostrarModalNuevoAutor = ref(false);
const busquedaAutor = ref("");
const nuevoAutor = ref({ identificacion: "", nombre: "", apellido: "", correo: "" });

const autoresFiltrados = computed(() => {
  const term = busquedaAutor.value.toLowerCase();
  return autores.value.filter(
    (a) =>
      `${a.nombre} ${a.apellido}`.toLowerCase().includes(term) ||
      a.identificacion?.toLowerCase().includes(term)
  );
});

const abrirModalAutores = () => (mostrarModalAutores.value = true);
const cerrarModalAutores = () => (mostrarModalAutores.value = false);
const abrirModalNuevoAutor = () => {
  cerrarModalAutores();
  mostrarModalNuevoAutor.value = true;
};
const cerrarModalNuevoAutor = () => (mostrarModalNuevoAutor.value = false);

const seleccionarAutor = (autor) => {
  const tipo = prompt(`Tipo de participación de ${autor.nombre} ${autor.apellido} (Autor/Coautor):`);
  if (tipo) {
    form.value.autores.push({
      id: autor.id,
      nombre_completo: `${autor.nombre} ${autor.apellido}`,
      tipo_participacion: tipo,
    });
  }
  cerrarModalAutores();
};
const eliminarAutor = (index) => form.value.autores.splice(index, 1);

const guardarNuevoAutor = async () => {
  try {
    const res = await api.post("/autores/", nuevoAutor.value);
    autores.value.push({
      ...res.data,
      nombre_completo: `${res.data.nombre} ${res.data.apellido}`,
    });
    alert("✅ Autor agregado correctamente");
    cerrarModalNuevoAutor();
    mostrarModalAutores.value = true;
  } catch {
    alert("❌ Error al agregar autor");
  }
};

// ====================== ÁREAS ======================
const cargarAreas = async () => {
  const res = await api.get("/areas/");
  areas.value = res.data;
};

const cargarSubareas = async () => {
  if (!form.value.area) return;
  const res = await api.get("/subareas/");
  subareas.value = res.data.filter((s) => s.area === form.value.area);
};

// ====================== REGISTRO ======================
const registrarPonencia = async () => {
  loading.value = true;
  successMessage.value = "";
  errorMessage.value = "";

  try {
    const payload = {
      ...formDatos.value,
      ...form.value,
      autores: form.value.autores.map((a) => ({
        autor_id: a.id,
        tipo_participacion: a.tipo_participacion,
      })),
    };

    await api.post("/ponencias/registrar/", payload);
    successMessage.value = "✅ Ponencia registrada correctamente.";

    form.value = {
      area: "",
      subarea: "",
      fecha_publicacion: "",
      nombre_evento: "",
      nombre_ponencia: "",
      codigo_issn_isbn: "",
      autores: [],
    };
  } catch {
    errorMessage.value = "❌ Error al registrar ponencia.";
  } finally {
    loading.value = false;
  }
};

// ====================== ONMOUNT ======================
onMounted(async () => {
  try {
    await Promise.all([
      cargarAreas(),
      api.get("/autores/").then((res) => {
        autores.value = res.data.map((a) => ({
          ...a,
          nombre_completo: `${a.nombre} ${a.apellido}`,
        }));
      }),
    ]);
  } catch {
    errorMessage.value = "Error al cargar datos iniciales.";
  }
});
</script>

<style src="src/views/sgpc-fcvt.css"></style>