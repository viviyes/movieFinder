import { createStore } from "vuex";
const store = createStore({
    state: {
        // 用户信息对象 
        profile: {
            isLogin: false,
            token: ''
        }
    },
    mutations: {
        updateLogin (state, status) {
            state.profile.isLogin = status
          }
    },
    actions: {},
    getters: {
        getLogin (state) {
            return state.profile.isLogin
          }
    },
   	modules: {}
})

if (localStorage.getItem('vuex-state')) {
    store.replaceState(JSON.parse(localStorage.getItem('vuex-state')));
  }
  
  // 在 mutation 执行后保存 state 到 localStorage
  store.subscribe((mutation, state) => {
    localStorage.setItem('vuex-state', JSON.stringify(state));
  });
export default store;