<!-- ============================================================
   SGPC-FCVT - REGISTRO INSTITUCIONAL ULEAM (Edición Profesional 2025)
   Usando sistema unificado AuthView.css
=============================================================== -->

<template>
  <div class="auth-container">
    <Navbar />

    <div class="auth-wrapper">

      <!-- LOGO -->
      <div class="logo-container">
        <img
          src="../../assets/LOGO-ULEAM-VERTICAL.png"
          alt="Logo ULEAM"
          class="logo-uleam"
        />
      </div>

      <!-- TARJETA DE REGISTRO -->
      <div class="auth-card">

        <h2 class="auth-title">Crear Cuenta</h2>
        <p class="auth-subtitle">Complete los datos para registrarse</p>

        <form @submit.prevent="registrarUsuario" class="registro-form">

          <!-- Nombres -->
          <div class="input-group" :class="{ invalid: errors.nombres }">
            <label for="nombres">Nombres *</label>
            <input
              id="nombres"
              type="text"
              v-model="nombres"
              placeholder="Ingrese sus nombres"
              class="input-field"
              @input="limpiarError('nombres')"
            />
            <p v-if="errors.nombres" class="error-msg">{{ errors.nombres }}</p>
          </div>

          <!-- Apellidos -->
          <div class="input-group" :class="{ invalid: errors.apellidos }">
            <label for="apellidos">Apellidos *</label>
            <input
              id="apellidos"
              type="text"
              v-model="apellidos"
              placeholder="Ingrese sus apellidos"
              class="input-field"
              @input="limpiarError('apellidos')"
            />
            <p v-if="errors.apellidos" class="error-msg">{{ errors.apellidos }}</p>
          </div>

          <!-- Identificación -->
          <div class="input-group" :class="{ invalid: errors.identificacion }">
            <label for="identificacion">Identificación *</label>
            <input
              id="identificacion"
              type="text"
              v-model="identificacion"
              placeholder="Cédula o ID institucional"
              class="input-field"
              @input="limpiarError('identificacion')"
            />
            <p v-if="errors.identificacion" class="error-msg">
              {{ errors.identificacion }}
            </p>
          </div>

          <!-- Correo -->
          <div class="input-group" :class="{ invalid: errors.email }">
            <label for="email">Correo electrónico *</label>
            <input
              id="email"
              type="email"
              v-model="email"
              placeholder="ejemplo@correo.com"
              class="input-field"
              @input="limpiarError('email')"
            />
            <p v-if="errors.email" class="error-msg">{{ errors.email }}</p>
          </div>

          <!-- Contraseña -->
          <div class="input-group" :class="{ invalid: errors.password }">
            <label for="password">Contraseña *</label>

            <div class="password-container">
              <input
                id="password"
                :type="mostrarPassword ? 'text' : 'password'"
                v-model="password"
                placeholder="Mínimo 6 caracteres"
                class="input-field"
                @input="limpiarError('password')"
              />

              <span class="toggle-password" @click="togglePasswordVisibility">
                <!-- Mostrar -->
                <svg v-if="!mostrarPassword" class="icon-eye" viewBox="0 0 24 24">
                  <path d="M12 5C7 5 2.73 8.11 1 12c1.73 3.89 6 7 11 7s9.27-3.11 
                           11-7c-1.73-3.89-6-7-11-7zm0 12a5 5 0 110-10 5 5 0 010 10z"/>
                </svg>

                <!-- Ocultar -->
                <svg v-else class="icon-eye" viewBox="0 0 24 24">
                  <path d="M2 5l2-2 17 17-2 2-3.4-3.39A10.42 10.42 
                           0 0112 19c-5 0-9.27-3.11-11-7a12.7 12.7 
                           0 012.91-4.19L2 5zm9.95 4.12L9.88 7l-.46-.47A4.86 
                           4.86 0 0112 7a5 5 0 014.9 6.06l-1.42-1.42A3.5 
                           3.5 0 00112 8.5a3.4 3.4 0 00-.05.62z"/>
                </svg>
              </span>
            </div>

            <p v-if="errors.password" class="error-msg">{{ errors.password }}</p>
          </div>

          <!-- Mensajes -->
          <p v-if="error" class="error-msg backend-error">{{ error }}</p>
          <p v-if="success" class="success-msg">{{ success }}</p>

          <!-- Botón -->
          <button type="submit" class="btn-primary">
            Crear cuenta
          </button>

          <p class="auth-redirect">
            ¿Ya tiene cuenta?
            <button class="auth-link" @click="goToLogin">
              Inicie sesión aquí
            </button>
          </p>

        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import axios from "axios";

const router = useRouter();

const nombres = ref("");
const apellidos = ref("");
const identificacion = ref("");
const email = ref("");
const password = ref("");
const mostrarPassword = ref(false);
const errors = ref({});
const success = ref("");
const error = ref("");

const limpiarError = (campo) => {
  delete errors.value[campo];
  error.value = "";
};

const togglePasswordVisibility = () => {
  mostrarPassword.value = !mostrarPassword.value;
};

const goToLogin = () => {
  router.push("/login");
};

const validarCampos = () => {
  errors.value = {};

  if (nombres.value.length < 2)
    errors.value.nombres = "Ingrese un nombre válido.";

  if (apellidos.value.length < 2)
    errors.value.apellidos = "Ingrese un apellido válido.";

  if (identificacion.value.length < 5)
    errors.value.identificacion = "Identificación demasiado corta.";

  if (!email.value.includes("@"))
    errors.value.email = "Correo electrónico no válido.";

  if (!password.value.match(/^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d@$!%*?&]{6,}$/))
    errors.value.password =
      "Debe tener 6+ caracteres e incluir números y letras.";
};

const registrarUsuario = async () => {
  validarCampos();
  if (Object.keys(errors.value).length > 0) return;

  try {
    const res = await axios.post("http://127.0.0.1:8000/api/auth/register/", {
      nombres: nombres.value,
      apellidos: apellidos.value,
      identificacion: identificacion.value,
      email: email.value,
      password: password.value,
    });

    success.value = "Usuario registrado correctamente.";
    error.value = "";

    setTimeout(() => router.push("/login"), 1800);

  } catch (err) {
    error.value =
      err.response?.data?.detail ||
      err.response?.data?.email?.[0] ||
      "Error en el registro.";
    success.value = "";
  }
};
</script>

<style src="../AuthView.css"></style>
