<!-- ============================================================
   SGPC-FCVT - LOGIN INSTITUCIONAL ULEAM (Edición Profesional 2025)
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

      <!-- TARJETA DE LOGIN -->
      <div class="auth-card">

        <h2 class="auth-title">Iniciar Sesión</h2>
        <p class="auth-subtitle">Acceda con su correo institucional</p>

        <form @submit.prevent="login" class="login-form">

          <!-- Email -->
          <div class="input-group" :class="{ invalid: errors.email }">
            <label for="email">Correo institucional *</label>

            <input
              v-model="email"
              id="email"
              type="email"
              placeholder="correo@uleam.edu.ec"
              class="input-field"
              @input="clearError('email')"
            />

            <p v-if="errors.email" class="error-msg">{{ errors.email }}</p>
          </div>

          <!-- Contraseña -->
          <div class="input-group" :class="{ invalid: errors.password }">
            <label for="password">Contraseña *</label>

            <div class="password-container">
              <input
                v-model="password"
                id="password"
                :type="passwordVisible ? 'text' : 'password'"
                placeholder="Contraseña"
                class="input-field"
                @input="clearError('password')"
              />

              <span class="toggle-password" @click="togglePasswordVisibility">
                <!-- Mostrar -->
                <svg v-if="!passwordVisible" class="icon-eye" viewBox="0 0 24 24">
                  <path 
                    d="M12 5C7 5 2.73 8.11 1 12c1.73 3.89 6 7 11 7s9.27-3.11 
                       11-7c-1.73-3.89-6-7-11-7zm0 12a5 5 0 110-10 5 5 0 010 10z"/>
                </svg>

                <!-- Ocultar -->
                <svg v-else class="icon-eye" viewBox="0 0 24 24">
                  <path 
                    d="M2 5l2-2 17 17-2 2-3.4-3.39A10.42 10.42 0 0112 
                       19c-5 0-9.27-3.11-11-7a12.7 12.7 0 012.91-4.19L2 
                       5zm9.95 4.12L9.88 7l-.46-.47A4.86 4.86 
                       0 01112 7a5 5 0 014.9 6.06l-1.42-1.42A3.5 3.5 0 0012 
                       8.5a3.4 3.4 0 00-.05.62zM12 17a5 5 0 01-4.9-6.06l2.13 
                       2.13A3.5 3.5 0 0012 15.5a3.52 3.52 0 001.41-.29l2.1 
                       2.1A4.87 4.87 0 0112 17z"/>
                </svg>
              </span>
            </div>

            <p v-if="errors.password" class="error-msg">{{ errors.password }}</p>
          </div>

          <!-- Error backend -->
          <p v-if="error" class="error-msg backend-error">{{ error }}</p>

          <!-- Botón -->
          <button type="submit" class="btn-primary" :disabled="loading">
            {{ loading ? "Validando..." : "Iniciar sesión" }}
          </button>

          <p class="auth-redirect">
            ¿No tiene una cuenta?
            <button class="auth-link" @click="goToRegister">
              Regístrese aquí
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
import api from "../../api/axios";

const router = useRouter();

const email = ref("");
const password = ref("");
const passwordVisible = ref(false);
const errors = ref({});
const error = ref("");
const loading = ref(false);

// VALIDAR CAMPOS
const validateFields = () => {
  errors.value = {};

  if (!email.value.trim()) {
    errors.value.email = "El correo institucional es obligatorio.";
  } else if (!/^[a-zA-Z0-9._%+-]+@uleam\.edu\.ec$/.test(email.value)) {
    errors.value.email = "Debe ser un correo institucional @uleam.edu.ec";
  }

  if (!password.value.trim()) {
    errors.value.password = "La contraseña es obligatoria.";
  } else if (password.value.length < 6) {
    errors.value.password = "Debe tener al menos 6 caracteres.";
  }
};

const clearError = (field) => {
  delete errors.value[field];
  error.value = "";
};

const togglePasswordVisibility = () => {
  passwordVisible.value = !passwordVisible.value;
};

const goToRegister = () => {
  router.push("/register");
};

// LOGIN
const login = async () => {
  loading.value = true;
  error.value = "";

  validateFields();
  if (Object.keys(errors.value).length) {
    loading.value = false;
    return;
  }

  try {
    const response = await api.post("/auth/login/", {
      email: email.value,
      password: password.value,
    });

    localStorage.setItem("access_token", response.data.tokens.access);
    localStorage.setItem("refresh_token", response.data.tokens.refresh);
    localStorage.setItem("rol", response.data.user.rol);
    localStorage.setItem("nombres", response.data.user.nombres);

    router.replace("/home");

  } catch (err) {
    if (err.response?.status === 401)
      error.value = "Correo o contraseña incorrectos.";
    else if (err.response?.status === 400)
      error.value = "Complete los campos correctamente.";
    else
      error.value = "Error en el servidor. Intente nuevamente.";
  }

  loading.value = false;
};
</script>

<style src="../AuthView.css"></style>
