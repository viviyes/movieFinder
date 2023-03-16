<template>
  <div class="title">
    Browse your personal information
  </div>
  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <div class="first-line">User Name:</div>
      </el-col>
      <el-col :span="10">
        <div class="first-line">WenboZhou122</div>
      </el-col>
    </el-row>
  </div>
  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <div class="other-line">Phone NUM: </div>
      </el-col>
      <el-col :span="10">
        <div class="other-line">+8615283432312</div>
      </el-col>
    </el-row>
  </div>
  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <div class="other-line">E-Mail:</div>
      </el-col>
      <el-col :span="10">
        <div class="other-line">wenbozhou@gmail.com</div>
      </el-col>
    </el-row>
  </div>
  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <div class="other-line">Registration Time:</div>
      </el-col>
      <el-col :span="10">
        <div class="other-line">2023/3/1</div>
      </el-col>
    </el-row>
  </div>
  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <div class="other-line">Login Time:</div>
      </el-col>
      <el-col :span="10">
        <div class="other-line">2023/3/4 20:18</div>
      </el-col>
    </el-row>
  </div>


</template>

<script>
export default {
  name: "CurrentUserInf"
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Raleway');



.title{
  margin-right: 25%;
  padding-top: 6%;
  font-size: 30px;
  font-family: "Raleway", "sans-serif";
  color: #c6c6cd;
}
.first-line {
  float: left;
  margin-top: 55px;
  font-size: 15px;
  font-family: "Raleway", "sans-serif";
  color: #c6c6cd;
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