<template>
  <div class="title">Modify your personal information</div>
  <el-form :model="form">
    <div class="each-line">
      <el-row>
        <el-col :span="6">
          <div class="first-line">E-mail:</div>
        </el-col>
        <el-col :span="10" class="first-input">
          <el-input size="small" v-model="email" readonly />
        </el-col>
      </el-row>
    </div>
    <div class="each-line">
      <el-row>
        <el-col :span="6">
          <div class="other-line">User Name:</div>
        </el-col>

        <el-col :span="10" class="other-input">
          <el-input size="small" v-model="changeform.user_name" />
        </el-col>
      </el-row>
    </div>
    <div class="each-line">
      <el-row>
        <el-col :span="6">
          <div class="other-line">Phone NUM:</div>
        </el-col>
        <el-col :span="10" class="other-input">
          <el-input size="small" v-model="changeform.phone_num" />
        </el-col>
      </el-row>
    </div>
    <div class="each-line">
      <el-row>
        <el-col :span="6">
          <div class="other-line">Old Password:</div>
        </el-col>
        <el-col :span="10" class="other-input">
          <el-input
            size="small"
            type="password"
            placeholder="Please input your old password"
            show-password
            v-model="changeform.old_password"
          />
        </el-col>
      </el-row>
    </div>
    <div class="each-line">
      <el-row>
        <el-col :span="6">
          <div class="other-line">New Password:</div>
        </el-col>
        <el-col :span="10" class="other-input">
          <el-input
            size="small"
            type="password"
            placeholder="Please input your new password"
            show-password
            v-model="changeform.new_password"
          />
        </el-col>
      </el-row>
    </div>

    <el-button class="search-button" type="primary" color="#1d1d1d" @click="onSubmit">SUBMIT</el-button>
  </el-form>
</template>

<script>
import { ref, onMounted, reactive } from 'vue'
import { ElNotification } from 'element-plus'
import axios from 'axios'

// export default {
//   created() {
//     this.getuserInfo()
//   },
//   data() {
//     return {
//       // Change default with
//       username: '',
//       phonenum: '',
//       password: '',
//       repeatpassword: '',
//       email: '',
//       user: {},
//     }
//   },
//   methods: {
//     onSubmit() {
//       console.log(this.username)
//       console.log(this.password)
//       console.log(this.email)
//     },
//     getuserInfo() {
//       let user = JSON.parse(localStorage.getItem('user'))
//       this.user = user
//       console.log(user)
//       this.username = user.user_name
//       this.phonenum = user.phone_num
//       this.email = user.email
//     },
//   },
// }
export default {
  setup() {
    const changeform = reactive({
      // 使用 reactive 函数创建响应式对象
      user_id: '',
      user_name: '',
      phone_num: '',
      old_password: '',
      new_password: '',
    })
    const username = ref('')
    const phonenum = ref('')
    const oldpassword = ref('')
    const newpassword = ref('')
    const email = ref('')
    const user = ref({})

    const getuserInfo = () => {
      let userObj = JSON.parse(localStorage.getItem('user'))
      user.value = userObj
      console.log(userObj)
      changeform.user_name = userObj.user_name
      changeform.phone_num = userObj.phone_num
      changeform.user_id = userObj.id
      email.value = userObj.email
      // changeform.log('-----------', userObj)
    }

    onMounted(() => {
      getuserInfo()
    })

    // 这个按钮提交更改后的信息
    function onSubmit() {
          console.log('dataaaaaaa',changeform);

      if (
        changeform.user_name||
        changeform.phone_num
        
      ) {
        if((changeform.old_password&&changeform.new_password=="")||(changeform.old_password==""&&changeform.new_password)){
            ElNotification({
                title: 'Warning',
                message: 'You can not only submit old password or new password!',
                type: 'warning',
            })
            return;
        }
        try {
          axios
            .post('/moapi/user_edit/edit_user', {
              user_id: changeform.user_id,
              user_name: changeform.user_name,
              phone_num: changeform.phone_num,
              old_password: changeform.old_password,
              new_password: changeform.new_password,
            })
            .then((res) => {
              if(res.status==201){
                ElNotification({
                  title: 'Error',
                  message: 'Old password is wrong!',
                  type: 'error',
                })
                return;
              }
              let userObj = JSON.parse(localStorage.getItem('user'))
              userObj.user_name=changeform.user_name;
              userObj.phone_num=changeform.phone_num;

              localStorage.setItem('user', JSON.stringify(userObj))
              console.log(res)
              ElNotification({
                title: 'Success',
                message: 'Modify success!',
                type: 'success',
              })
              location.reload();
            })
        }
        catch (error) {
          console.log(error)
          ElNotification({
            title: 'Error',
            message: 'The old password is wrong',
            type: 'error',
          })
        }
        
      } else {
        ElNotification({
          title: 'Warning',
          message: 'You can not submit empty value!',
          type: 'warning',
        })
      }
    }

    return {
      username,
      phonenum,
      oldpassword,
      newpassword,
      email,
      user,
      changeform,
      onSubmit,
      getuserInfo,
    }
  },
}
</script>

<style lang="less" scoped>
@import url('https://fonts.googleapis.com/css2?family=Raleway');
@import url('https://fonts.googleapis.com/css2?family=Orbitron');

.title {
  margin-left: 60px;
  margin-right: 25%;
  padding-top: 6%;
  font-size: 30px;
  font-family: 'Raleway', 'sans-serif';
  color: white;
}

.search-button {
  display: inline-block;
  width: 25%;
  height: 40px;
  margin-top: 40px;
  font-size: 20px;
  color: #dd5239;
  font-family: 'Orbitron', 'sans-serif';
  background-color: #1d1d1d;
  margin-left: 60px;
}

.first-line {
  float: left;
  margin-top: 55px;
  font-size: 15px;
  font-family: 'Raleway', 'sans-serif';
  // color: white;
  color: #c6c6cd;
  // border-bottom: 1px solid #fff;
}

.first-input {
  float: left;
  margin-top: 50px;
  color: white;
}

.other-input {
  float: left;
  margin-top: 25px;
  color: white;
}

.other-line {
  float: left;
  margin-top: 30px;
  font-size: 15px;
  font-family: 'Raleway', 'sans-serif';
  color: #c6c6cd;
}

.each-line {
  // border-bottom-width: 1px;
  // border-bottom-style: solid;
  // border-bottom-color: #dd5239;
  width: 83%;
  margin-left: 10%;
}

/* 调整input的样式 */
/deep/ .el-input--small .el-input__inner {
  width: 450px;
  background-color: #2b2a2aab;
}
/deep/ .el-input--small .el-input__wrapper {
  background-color: #2d2c2cab;
}
/deep/ .el-input--small {
  --el-input-height: 35px;
}
/deep/ .el-input__wrapper {
  margin-bottom: 10px;
}
/deep/ .el-col .el-col-6 {
  border-bottom: 1px solid #fff;
}
/deep/ .el-input {
  --el-input-placeholder-color: #8e8e8f;
  // --el-input-focus-border: #dd5239;
  --el-input-focus-border-color: #669ce4d6;
  font-size: 15px;
}
/deep/ .el-input__inner {
  color: #c6c6cd;
}
</style>
