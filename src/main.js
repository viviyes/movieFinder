import { createApp, provide, inject, reactive } from 'vue'
import App from './App.vue'
import router from './router'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import './assets/css/reset.css'
import './assets/css/tailwind.css'
import store from './store';
import axios from 'axios'

const globalState = reactive({
    username: '',
    email: '',
    phone: '',
    password: '',
  })
const app = createApp(App);

// app.provide('globalState', globalState)
// 注册状态管理
app.use(store);
// 注册 ElementPlus 插件
app.use(ElementPlus);

// 注册路由器
app.use(router);

// app.config.globalProperties.$axios = axios
// app.config.globalProperties.$http=axios;
// 挂载应用程序
app.mount('#app');