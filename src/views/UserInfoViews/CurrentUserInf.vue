<template>
  <div class="title">
    Browse your personal information
  </div>
  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <div class="first-line small-title">User Name:</div>
      </el-col>
      <el-col :span="10">
        <div class="first-line">{{state.username}}</div>
      </el-col>
    </el-row>
  </div>
  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <div class="other-line small-title">Phone NUM: </div>
      </el-col>
      <el-col :span="10">
        <div class="other-line">{{state.phonenum}}</div>
      </el-col>
    </el-row>
  </div>
  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <div class="other-line small-title">E-Mail:</div>
      </el-col>
      <el-col :span="10">
        <div class="other-line">{{state.email}}</div>
      </el-col>
    </el-row>
  </div>
  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <div class="other-line small-title">Registration Time:</div>
      </el-col>
      <el-col :span="10">
        <div class="other-line">{{state.register_time}}</div>
      </el-col>
    </el-row>
  </div>


</template>

<script>
import { reactive, onMounted } from 'vue';
export default {

  name: "CurrentUserInf",
  setup() {
    const state = reactive({
      username: '',
      phonenum: '',
      password: '',
      repeatpassword: '',
      email: '',
      register_time: '',
      user:{}
    });

    const getuserInfo = () => {
      let user = JSON.parse(localStorage.getItem('user'))
      state.user = user
      console.log('这是currentuserinfo页面的user',user)
      state.username = user.user_name;
      state.phonenum = user.phone_num;
      state.email = user.email;
      state.register_time = user.register_time;
      console.log('这是currentuserinfo页面的state',state);
    };

    onMounted(() => {
      getuserInfo();
    });


    return {
      state,
    };
  },
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Raleway');



.title{
  margin-left: 60px;
  padding-top: 6%;
  font-size: 30px;
  font-family: "Raleway", "sans-serif";
  color: white;
}
.first-line {
  float: left;
  margin-top: 55px;
  font-size: 15px;
  /* font-family: "Raleway", "sans-serif"; */
  color: white;
}
.other-line {
  float: left;
  margin-top: 30px;
  font-size: 16px;
  /* font-family: "Raleway", "sans-serif"; */
  color: white;
}

.each-line {

  border-bottom-width: 1px;
  border-bottom-style: solid;
  border-bottom-color: #dd5239;
  width: 80%;
  margin-left: 10%;
}

.small-title {
  color: #c6c6cd;
}

</style>