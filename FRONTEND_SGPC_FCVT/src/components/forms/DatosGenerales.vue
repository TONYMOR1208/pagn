<template>
  <div class="datos-generales">
    <!-- 🏛️ Facultad -->
    <div class="input-group">
      <label for="facultad">Facultad *</label>
      <select v-model="localForm.facultad" id="facultad" required @change="onFacultadChange">
        <option disabled value="">Seleccione una facultad</option>
        <option v-for="f in facultades" :key="f.id" :value="f.id">{{ f.nombre }}</option>
      </select>
    </div>

    <!-- 🎓 Carrera -->
    <div class="input-group">
      <label for="carrera">Carrera *</label>
      <select v-model="localForm.carrera" id="carrera" required @change="onCarreraChange">
        <option disabled value="">Seleccione una carrera</option>
        <option v-for="c in carreras" :key="c.id" :value="c.id">{{ c.nombre }}</option>
      </select>
    </div>

    <!-- 📘 Proyecto -->
    <div class="input-group">
      <label for="proyecto">Proyecto asociado *</label>
      <select v-model="localForm.proyecto" id="proyecto" required>
        <option disabled value="">Seleccione un proyecto</option>
        <option v-for="p in proyectos" :key="p.id" :value="p.id">{{ p.nombre }}</option>
      </select>
    </div>

    <!-- 🧠 Área -->
    <div class="input-group">
      <label for="area">Área *</label>
      <select v-model="localForm.area" id="area" required @change="cargarSubareas">
        <option disabled value="">Seleccione un área</option>
        <option v-for="a in areas" :key="a.id" :value="a.id">{{ a.nombre }}</option>
      </select>
    </div>

    <!-- 🧩 Subárea -->
    <div class="input-group">
      <label for="subarea">Subárea *</label>
      <select v-model="localForm.subarea" id="subarea" required>
        <option disabled value="">Seleccione una subárea</option>
        <option v-for="s in subareas" :key="s.id" :value="s.id">{{ s.nombre }}</option>
      </select>
    </div>

    <!-- 🌎 País -->
    <div class="input-group">
      <label for="pais">País *</label>
      <select v-model="localForm.pais" id="pais" required @change="onPaisChange">
        <option disabled value="">Seleccione un país</option>
        <option v-for="p in paises" :key="p.id" :value="p.id">{{ p.nombre }}</option>
      </select>
    </div>

    <!-- 🏙️ Ciudad -->
    <div class="input-group">
      <label for="ciudad">Ciudad *</label>
      <select v-model="localForm.ciudad" id="ciudad" required>
        <option disabled value="">Seleccione una ciudad</option>
        <option v-for="c in ciudades" :key="c.id" :value="c.id">{{ c.nombre }}</option>
      </select>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from "vue";
import api from "../../api/axios";

const props = defineProps({
  modelValue: Object,
});
const emit = defineEmits(["update:modelValue"]);

const localForm = ref({
  facultad: "",
  carrera: "",
  proyecto: "",
  area: "",
  subarea: "",
  pais: "",
  ciudad: "",
});

// sincronización bidireccional
watch(localForm, (val) => emit("update:modelValue", val), { deep: true });
watch(
  () => props.modelValue,
  (val) => Object.assign(localForm.value, val),
  { deep: true, immediate: true }
);

// ==================== LISTAS ====================
const facultades = ref([]);
const carreras = ref([]);
const proyectos = ref([]);
const paises = ref([]);
const ciudades = ref([]);
const areas = ref([]);
const subareas = ref([]);

// ==================== CARGAS ====================
const cargarFacultades = async () => {
  facultades.value = (await api.get("/facultades/")).data;
};

const cargarCarreras = async () => {
  if (!localForm.value.facultad) return;
  carreras.value = (await api.get(`/carreras/?facultad=${localForm.value.facultad}`)).data;
};

const cargarProyectos = async () => {
  if (!localForm.value.carrera) return;
  proyectos.value = (await api.get(`/proyectos/?carrera=${localForm.value.carrera}`)).data;
};

const cargarAreas = async () => {
  areas.value = (await api.get("/areas/")).data;
};

const cargarSubareas = async () => {
  if (!localForm.value.area) return;
  const res = await api.get("/subareas/");
  subareas.value = res.data.filter((s) => s.area === localForm.value.area);
};

const cargarPaises = async () => {
  paises.value = (await api.get("/paises/")).data;
};

const cargarCiudades = async () => {
  if (!localForm.value.pais) return;
  ciudades.value = (await api.get(`/ciudades/?pais=${localForm.value.pais}`)).data;
};

// ==================== EVENTOS ====================
const onFacultadChange = async () => {
  localForm.value.carrera = "";
  localForm.value.proyecto = "";
  await cargarCarreras();
};

const onCarreraChange = async () => {
  localForm.value.proyecto = "";
  await cargarProyectos();
};

const onPaisChange = async () => {
  localForm.value.ciudad = "";
  await cargarCiudades();
};

// ==================== ON MOUNT ====================
onMounted(async () => {
  await Promise.all([cargarFacultades(), cargarPaises(), cargarAreas()]);
});
</script>

<style scoped>
.datos-generales {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
.input-group {
  display: flex;
  flex-direction: column;
}
label {
  font-weight: 600;
  margin-bottom: 4px;
}
select,
input {
  padding: 8px;
  border: 1px solid #d1d5db;
  border-radius: 8px;
}
</style>
