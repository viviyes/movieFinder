<template>
  <div class="title">
    Modify your personal information
  </div>
  <el-form :model="form">
    <div class="each-line">
      <el-row>
        <el-col :span="6">
          <div class="first-line">User Name:</div>
        </el-col>

        <el-col :span="10" class="first-input">
          <el-input size="small" v-model="username"/>
        </el-col>
      </el-row>
    </div>
    <div class="each-line">
      <el-row>
        <el-col :span="6">
          <div class="other-line">Phone NUM:</div>
        </el-col>
        <el-col :span="10" class="other-input">
          <el-input size="small" v-model="phonenum"/>
        </el-col>
      </el-row>
    </div>
    <div class="each-line">
      <el-row>
        <el-col :span="6">
          <div class="other-line">New Password:</div>
        </el-col>
        <el-col :span="10" class="other-input">
          <el-input size="small" type="password"
                    placeholder="Please input your new password"
                    show-password v-model="password"/>
        </el-col>
      </el-row>
    </div>
    <div class="each-line">
      <el-row>
        <el-col :span="6">
          <div class="other-line">Repeat Password:</div>
        </el-col>
        <el-col :span="10" class="other-input">
          <el-input size="small" type="password"
                    placeholder="Please repeat your new password"
                    show-password v-model="repeatpassword"/>
        </el-col>
      </el-row>
    </div>
    <div class="each-line">
      <el-row>
        <el-col :span="6">
          <div class="other-line">E-mail:</div>
        </el-col>
        <el-col :span="10" class="other-input">
          <el-input size="small" v-model="email"/>
        </el-col>
      </el-row>
    </div>
    <el-button class="search-button" type="primary" color="#1d1d1d" @click="onSubmit">SUBMIT</el-button>
  </el-form>

</template>

<script>
export default {
  data() {
    return {
      // Change default with
      username: "wenbo",
      phonenum: "172633323341",
      password: "",
      repeatpassword: "",
      email: "wenbozhou@gmail.com",
    };
  },
  methods: {
    onSubmit() {
      console.log(this.username);
      console.log(this.password);
      console.log(this.email);
    },
  },
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Raleway');
@import url('https://fonts.googleapis.com/css2?family=Orbitron');

.title{
  margin-right: 25%;
  padding-top: 6%;
  font-size: 30px;
  font-family: "Raleway", "sans-serif";
  color: #c6c6cd;
}

.search-button {

  display: inline-block;
  width: 25%;
  height: 40px;
  margin-top: 40px;
  font-size: 20px;
  color: #dd5239;
  font-family: "Orbitron", "sans-serif";
}

.first-line {
  float: left;
  margin-top: 55px;
  font-size: 15px;
  font-family: "Raleway", "sans-serif";
  color: #c6c6cd;
}

.first-input {

  float: left;
  margin-top: 50px;
}

.other-input {
  float: left;
  margin-top: 25px;
}

.other-line {
  float: left;
  margin-top: 30px;
  font-size: 15px;
  font-family: "Raleway", "sans-serif";
  color: #c6c6cd;
}

.each-line {

  border-bottom-width: 1px;
  border-bottom-style: solid;
  border-bottom-color: #dd5239;
  width: 80%;
  margin-left: 10%;
}

</style>