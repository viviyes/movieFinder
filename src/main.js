import { createApp, reactive } from 'vue'
import App from './App.vue'
import router from './router'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import './assets/css/reset.css'
import './assets/css/tailwind.css'
import store from './store';

const globalState = reactive({
    username: '',
    email: '',
    phone: '',
    password: '',
  })
const app = createApp(App);

app.use(store);
app.use(ElementPlus);
app.use(router);
app.mount('#app');