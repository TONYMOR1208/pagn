<template>
  <div class="registro-container">
    <Navbar />

    <div class="card">
      <h2 class="title">Registro de Capítulo de Libro</h2>

      <form @submit.prevent="registrarCapitulo" class="form-capitulo">
        <!-- 🧩 DATOS GENERALES -->
        <DatosGenerales v-model="formDatos" />

        <!-- 📘 Datos específicos del capítulo -->
        <div class="input-group">
          <label for="nombre_capitulo">Nombre del capítulo *</label>
          <input v-model="form.nombre_capitulo" id="nombre_capitulo" type="text" required />
        </div>

        <div class="input-group">
          <label for="nombre_libro">Nombre del libro *</label>
          <input v-model="form.nombre_libro" id="nombre_libro" type="text" required />
        </div>

        <div class="input-group">
          <label for="codigo_isbn">Código ISBN</label>
          <input v-model="form.codigo_isbn" id="codigo_isbn" type="text" />
        </div>

        <div class="input-group">
          <label for="editorial_compilador">Editorial / Compilador</label>
          <input v-model="form.editorial_compilador" id="editorial_compilador" type="text" />
        </div>

        <div class="input-group">
          <label for="link_capitulo">Link del capítulo</label>
          <input v-model="form.link_capitulo" id="link_capitulo" type="url" placeholder="https://..." />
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
          {{ loading ? "Registrando..." : "Registrar Capítulo" }}
        </button>
      </form>
    </div>

    <!-- ================= MODALES ================= -->
    <div v-if="mostrarModalAutores" class="modal-overlay" @click.self="cerrarModalAutores">
      <div class="modal-content">
        <h3>Seleccionar Autor</h3>
        <input v-model="busquedaAutor" placeholder="Buscar autor..." class="input-busqueda" />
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
          <input v-model="nuevoAutor.identificacion" type="text" required />
        </div>

        <div class="input-group">
          <label>Nombre *</label>
          <input v-model="nuevoAutor.nombre" type="text" required />
        </div>

        <div class="input-group">
          <label>Apellido *</label>
          <input v-model="nuevoAutor.apellido" type="text" required />
        </div>

        <div class="input-group">
          <label>Correo *</label>
          <input v-model="nuevoAutor.correo" type="email" required />
        </div>

        <div class="input-group">
          <label>Afiliación *</label>
          <select v-model="nuevoAutor.afiliacion" required>
            <option value="" disabled>Seleccione afiliación</option>
            <option value="docente">Docente</option>
            <option value="estudiante">Estudiante</option>
            <option value="externo">Externo</option>
          </select>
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
const formDatos = ref({}); // Datos generales (facultad, carrera, etc.)
const form = ref({
  nombre_capitulo: "",
  nombre_libro: "",
  codigo_isbn: "",
  editorial_compilador: "",
  link_capitulo: "",
  autores: [],
});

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
  afiliacion: "",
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

const cerrarModalNuevoAutor = () => {
  nuevoAutor.value = {
    identificacion: "",
    nombre: "",
    apellido: "",
    correo: "",
    afiliacion: "",
  };
  mostrarModalNuevoAutor.value = false;
};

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
    alert("✅ Autor agregado correctamente.");
    cerrarModalNuevoAutor();
    mostrarModalAutores.value = true;
  } catch {
    alert("❌ Error al agregar autor.");
  }
};

// ==================== ENVÍO DEL FORMULARIO ====================
const registrarCapitulo = async () => {
  loading.value = true;
  try {
    const payload = {
      ...formDatos.value,
      ...form.value,
      autores: form.value.autores.map((a) => ({
        id: a.id, // ← CORREGIDO
        tipo_participacion: a.tipo_participacion,
      })),
    };

    await api.post("/capitulos-libro/", payload);
    alert("✅ Capítulo registrado correctamente.");

    // limpiar formulario
    Object.keys(form.value).forEach((k) =>
      Array.isArray(form.value[k]) ? (form.value[k] = []) : (form.value[k] = "")
    );
  } catch (error) {
    console.error(error);
    alert("❌ Error al registrar capítulo.");
  } finally {
    loading.value = false;
  }
};
</script>

<style src="src/views/sgpc-fcvt.css"></style>
