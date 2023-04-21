import { createStore } from "vuex";
const store = createStore({
    state: {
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
  
  // save state to localStorage after mutation
  store.subscribe((mutation, state) => {
    localStorage.setItem('vuex-state', JSON.stringify(state));
  });
export default store;