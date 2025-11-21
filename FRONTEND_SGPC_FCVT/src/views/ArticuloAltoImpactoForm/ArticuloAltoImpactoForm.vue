<template>
  <div class="registro-container">
    <Navbar />

    <div class="card">
      <h2 class="title">Registro de Artículo de Alto Impacto</h2>

      <form @submit.prevent="registrarArticuloAltoImpacto" class="form-articulo">
        <!-- 🧩 COMPONENTE DE DATOS GENERALES -->
        <DatosGenerales v-model="formDatos" />

        <!-- 📚 Fuente -->
        <div class="input-group">
          <label for="fuente">Fuente *</label>
          <select v-model="form.fuente" id="fuente" required>
            <option disabled value="">Seleccione una fuente</option>
            <option v-for="f in fuentes" :key="f" :value="f">{{ f }}</option>
          </select>
        </div>

        <!-- 📝 Datos del artículo -->
        <div class="input-group">
          <label>Nombre del artículo *</label>
          <input v-model="form.nombre_articulo" required />
        </div>

        <div class="input-group">
          <label>Base de datos indexada *</label>
          <input v-model="form.base_datos_indexada" required />
        </div>

        <div class="input-group">
          <label>DOI *</label>
          <input v-model="form.codigo_doi" required />
        </div>

        <div class="input-group">
          <label>ISSN</label>
          <input v-model="form.codigo_issn" />
        </div>

        <div class="input-group">
          <label>Nombre de la revista</label>
          <input v-model="form.nombre_revista" />
        </div>

        <div class="input-group">
          <label>Número de revista</label>
          <input v-model="form.numero_revista" />
        </div>

        <div class="input-group">
          <label>Link publicación</label>
          <input v-model="form.link_publicacion" type="url" />
        </div>

        <div class="input-group">
          <label>Factor de impacto</label>
          <input v-model="form.factor_impacto" />
        </div>

        <!-- Cuartil -->
        <div class="input-group">
          <label for="cuartil">Cuartil</label>
          <select v-model="form.cuartil" id="cuartil">
            <option disabled value="">Seleccione</option>
            <option v-for="q in cuartiles" :key="q" :value="q">{{ q }}</option>
          </select>
        </div>

        <!-- Fecha -->
        <div class="input-group">
          <label for="fecha_publicacion">Fecha de publicación *</label>
          <input v-model="form.fecha_publicacion" type="date" required />
        </div>

        <!-- PDF -->
        <div class="input-group">
          <label for="archivo_pdf">Archivo PDF</label>
          <input type="file" accept=".pdf" @change="onFileChange" />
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
          {{ loading ? "Registrando..." : "Registrar Artículo" }}
        </button>
      </form>
    </div>

    <!-- MODAL AUTORES -->
    <div v-if="mostrarModalAutores" class="modal-overlay" @click.self="cerrarModalAutores">
      <div class="modal-content">
        <h3>Seleccionar Autor</h3>
        <input type="text" v-model="busquedaAutor" placeholder="Buscar autor..." class="input-busqueda" />
        <div class="lista-autores">
          <div
            v-for="a in autoresFiltrados"
            :key="a.id"
            class="autor-item"
            @click="seleccionarAutor(a)"
          >
            {{ a.nombre_completo }} ({{ a.identificacion }})
          </div>
        </div>
        <div class="modal-actions">
          <button class="btn-agregar-autor" @click="abrirModalNuevoAutor">
            Agregar Autor
          </button>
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
          <input v-model="nuevoAutor.correo" type="email" />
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
import { ref, computed } from "vue";
import api from "../../api/axios";
import DatosGenerales from "../../components/forms/DatosGenerales.vue";

// ==================== FORMULARIOS ====================
const formDatos = ref({}); // Datos generales reutilizables

const form = ref({
  fuente: "",
  nombre_articulo: "",
  base_datos_indexada: "",
  codigo_doi: "",
  codigo_issn: "",
  nombre_revista: "",
  numero_revista: "",
  link_publicacion: "",
  factor_impacto: "",
  cuartil: "",
  fecha_publicacion: "",
  archivo_pdf: null,
  autores: [],
});

const fuentes = ["Titulación", "Proyecto", "Maestría", "Otro"];
const cuartiles = ["Q1", "Q2", "Q3", "Q4"];
const loading = ref(false);

// ==================== AUTORES ====================
const autores = ref([]);
const mostrarModalAutores = ref(false);
const mostrarModalNuevoAutor = ref(false);
const busquedaAutor = ref("");
const nuevoAutor = ref({
  identificacion: "",
  nombre: "",
  apellido: "",
  correo: "",
});

const autoresFiltrados = computed(() => {
  const term = busquedaAutor.value.toLowerCase();
  return autores.value.filter(
    (a) =>
      a.nombre_completo.toLowerCase().includes(term) ||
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
  const tipo = prompt(`Tipo de participación de ${autor.nombre_completo} (Autor/Coautor):`);
  if (tipo) {
    form.value.autores.push({
      id: autor.id,
      nombre_completo: autor.nombre_completo,
      tipo_participacion: tipo,
    });
  }
  cerrarModalAutores();
};
const eliminarAutor = (index) => form.value.autores.splice(index, 1);

const guardarNuevoAutor = async () => {
  try {
    const res = await api.post("/autores/", nuevoAutor.value);
    autores.value.push(res.data);
    alert("✅ Autor agregado correctamente");
    cerrarModalNuevoAutor();
    mostrarModalAutores.value = true;
  } catch {
    alert("❌ Error al agregar autor");
  }
};

// ==================== ENVÍO DEL FORMULARIO ====================
const registrarArticuloAltoImpacto = async () => {
  loading.value = true;
  try {
    const payload = {
      ...formDatos.value,
      ...form.value,
      autores: form.value.autores.map((a) => ({
        autor_id: a.id,
        tipo_participacion: a.tipo_participacion,
      })),
    };

    const formData = new FormData();
    for (const [key, value] of Object.entries(payload)) {
      if (key === "autores") continue;
      if (value) formData.append(key, value);
    }
    formData.append("autores", JSON.stringify(payload.autores));

    await api.post("/articulos/registrar/", formData, {
      headers: { "Content-Type": "multipart/form-data" },
    });

    alert("✅ Artículo registrado correctamente");
  } catch {
    alert("❌ Error al registrar artículo");
  } finally {
    loading.value = false;
  }
};

const onFileChange = (e) => (form.value.archivo_pdf = e.target.files[0]);
</script>

<style src="src/views/sgpc-fcvt.css"></style>
