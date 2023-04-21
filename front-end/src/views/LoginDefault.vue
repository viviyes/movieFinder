<template>
  <div>
    <router-view></router-view>
  </div>
</template>


<script>
import Login from '../components/LoginRegister/Login.vue'
import Register from '../components/LoginRegister/Register.vue'
export default {
  components:{
    Login,
    Register,
  }
}
</script>

<style lang="less" scoped>
h1 {
  text-align: center;
  margin-bottom: 20px;
    font-size: 50px;
  font-weight: bold;
  color: #dd5239;
  font-family: "Orbitron", "sans-serif";
  margin-top: 6%;
}
</style>