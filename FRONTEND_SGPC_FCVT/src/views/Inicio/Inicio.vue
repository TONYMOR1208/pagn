<template>
  <div class="inicio-container">

    <div class="inicio-card">
      <h1 class="inicio-title">Bienvenido al SGPC FCVT</h1>

      <p class="inicio-text">
        Explora y gestiona la producción científica de la facultad.
      </p>

      <div class="inicio-actions">
        <button @click="goLogin" class="btn btn-login">Iniciar sesión</button>
        <button @click="goRegister" class="btn btn-register">Registrarse</button>
      </div>
    </div>

  </div>
</template>

<script setup>
import { useRouter } from "vue-router";

const router = useRouter();

const goLogin = () => router.push("/login");
const goRegister = () => router.push("/register");
</script>

<style src="./Inicio.css"></style>
