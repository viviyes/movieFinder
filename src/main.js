import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import './assets/css/reset.css'
import './assets/css/tailwind.css'
import axios from 'axios'


const app = createApp(App);

// 注册 ElementPlus 插件
app.use(ElementPlus);

// 注册路由器
app.use(router);

// app.config.globalProperties.$axios = axios
// app.config.globalProperties.$http=axios;
// 挂载应用程序
app.mount('#app');