import { createApp } from "vue";
import App from "./App.vue";
import router from "./router";

// 🟦 IMPORTAMOS PINIA
import { createPinia } from "pinia";

const app = createApp(App);

// 🟦 CREAMOS LA INSTANCIA DE PINIA
const pinia = createPinia();

// 🟦 REGISTRAMOS PINIA ANTES DE MONTAR LA APP
app.use(pinia);

app.use(router);
app.mount("#app");
