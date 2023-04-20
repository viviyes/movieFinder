<template>
  <div>
    <h1 class="search-title">Security Questions</h1>
    <div id="wrapper">
      <label for="email" class="my-email">Please enter your Email here:</label>
      <input type="email" id="email" name="email" v-model="logform.email" required />

      <!-- check btn, to check wether email is correct -->
      <input v-if="!isCheckVisible" type="submit" value="Check" @click="toggleBox" />
      <router-link
        to="/logindefault/register"
        class="my-clickreg"
        v-if="!isCheckVisible"
      >Not have an account? Click here to register</router-link>

      <!-- This is the question part -->
      <div v-if="isAnswerVisible" class="questionPart">
        <!-- This is the part of question1 -->
        <label for="question1">Question 1:</label>
        <label for="question1">{{questions.q1}}</label>
        <input
          autocomplete="off"
          type="text"
          id="text"
          name="text"
          placeholder="Input your answer here"
          v-model="logform.answer1"
          required
        />

        <!-- This is the part of question2 -->
        <label for="question2">Question 2:</label>
        <label for="question2">{{questions.q2}}</label>
        <input
          autocomplete="off"
          type="text"
          id="text"
          name="text"
          placeholder="Input your answer here"
          v-model="logform.answer2"
          required
        />

        <!-- This is the part of uestion3 -->
        <label for="question3">Question 3:</label>
        <label for="question3">{{questions.q3}}</label>
        <input
          autocomplete="off"
          type="text"
          id="text"
          name="text"
          placeholder="Input your answer here"
          v-model="logform.answer3"
          required
        />
      </div>
      <!-- submit answer btn, check wether answers is correct -->
      <input v-if="isSubmitAnsVisible" type="submit" value="Submit Answer" @click="checkAnswer" />
      <router-link
        v-if="isSubmitAnsVisible"
        to="/logindefault/register"
        class="my-clickreg"
      >Want a new account? Click here to register</router-link>

      <!-- This is the part of modify password -->
      <div v-if="isPwdVisible" class="changePwd">
        <label for="password">New Password:</label>
        <input type="password" id="password" name="password" v-model="logform.newpass" required />

        <label for="password">Confirm Password:</label>
        <input type="password" id="password" name="password" v-model="logform.confirmpass" required />
      </div>
      <input v-if="isSubmitPwdVisible" type="submit" value="Submit Password" @click="submitPwd" />
      <router-link
        v-if="isSubmitAnsVisible"
        to="/logindefault/register"
        class="my-clickreg"
      >Want a new account? Click here to register</router-link>
    </div>
    <div class="my-clicklogin">
      <router-link to="/logindefault/login">Remembered your password? Click here to Login page</router-link>
    </div>
  </div>
</template>

<script>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { ElNotification } from 'element-plus'

export default {
  setup() {
    const logform = reactive({
      email: '',
      answer1: '',
      answer2: '',
      answer3: '',
      newpass: '',
      confirmpass: '',
    })
    const questions = reactive({
      q1: '',
      q2: '',
      q3: '',
    })

    const router = useRouter()
    const result = ref(null)
    const submitLogin = async () => {
      try {
        const response = await axios.post('/moapi/user_auth/login', {
          email: logform.email,
          password: logform.password,
        })

        result.value = response.data
        console.log(result.value)

        if (result.value.token) {
          console.log('ready to go to home page')
          localStorage.setItem('user', JSON.stringify(result.value.user))
          localStorage.setItem('username', result.value.user.user_name)
          router.push({ path: '/userinfo' })
        }
      } catch (error) {
        console.error(error)
      }
    }

    let isSubmitAnsVisible = ref(false)
    let isCheckVisible = ref(false)
    let isAnswerVisible = ref(false)
    function toggleBox() {
      if (logform.email) {
        axios
          .put(`/moapi/user_auth/forgot_password_1`, null, {
            headers: {
              email: logform.email,
            },
          })
          .then((res) => {
            console.log('res', res)

            if (res.status == 200) {
              ElNotification({
                title: 'Success',
                message: 'Email is correct.',
                type: 'success',
              })

              questions.q1 = res.data.password_forgot_question_1
              questions.q2 = res.data.password_forgot_question_2
              questions.q3 = res.data.password_forgot_question_3
              isAnswerVisible.value = !isAnswerVisible.value
              isCheckVisible.value = !isCheckVisible.value
              isSubmitAnsVisible.value = !isSubmitAnsVisible.value
            } else {
              console.log('The email is not correct')
              ElNotification({
                title: 'Error',
                message: 'We can not find your email.',
                type: 'error',
              })
            }
          })
      } else {
        console.log('email is empty')
        ElNotification({
          title: 'Warning',
          message: 'Email can not be empty.',
          type: 'warning',
        })
      }
    }

    // change password box show/unshow
    let isPwdVisible = ref(false)
    let isSubmitPwdVisible = ref(false)
    function checkAnswer() {
      if (logform.answer1 && logform.answer2 && logform.answer3) {
        isAnswerVisible.value = !isAnswerVisible.value
        isPwdVisible.value = !isPwdVisible.value
        isSubmitAnsVisible.value = !isSubmitAnsVisible.value
        isSubmitPwdVisible.value = !isSubmitPwdVisible.value
      } else {
        console.log('please input answer')
        ElNotification({
          title: 'Warning',
          message: 'Answer can not be empty.',
          type: 'warning',
        })
      }
    }

    // The password will be changed after btn submit
    function submitPwd() {
      if (
        logform.confirmpass &&
        logform.newpass &&
        logform.confirmpass === logform.newpass
      ) {
        console.log(logform)
        try {
          axios
            .post('/moapi/user_auth/forgot_password_2', {
              email: logform.email,
              answer_1: logform.answer1,
              answer_2: logform.answer2,
              answer_3: logform.answer3,
              new_password: logform.newpass,
            })
            .then((res) => {
              console.log('data', res.data)
              if (res.data.message == 'fail') {
                console.log('the answer is wrong')
                ElNotification({
                  title: 'Error',
                  message:
                    'The answer is wrong, failed to change the password.',
                  type: 'error',
                })
              } else {
                router.push({ path: '/logindefault/login' })
                ElNotification({
                  title: 'Congratulations!',
                  message: 'You have changed the password.',
                  type: 'success',
                })
              }
            })
        } catch (error) {
          console.log('the answer is wrong')
          ElNotification({
            title: 'Error',
            message: 'The answer is wrong, failed to change the password.',
            type: 'error',
          })
        }
      } else {
        console.log('password is not the same')
        ElNotification({
          title: 'Warning',
          message: 'The password is not the same.',
          type: 'warning',
        })
      }
    }

    return {
      logform,
      questions,
      submitLogin,
      toggleBox,
      isCheckVisible,
      isSubmitAnsVisible,
      isSubmitPwdVisible,
      isPwdVisible,
      isAnswerVisible,
      checkAnswer,
      submitPwd,
    }
  },
}
</script>

<style lang="less" scoped>
@import url('https://fonts.googleapis.com/css2?family=Raleway');
@import url('https://fonts.googleapis.com/css2?family=Orbitron');

* {
  margin: 0;
  font-family: 'Raleway', 'sans-serif';
}
#wrapper {
  position: relative;
  margin: 50px auto;
  margin-bottom: 0;
  width: 500px;
  background-color: #25252a;
  border-radius: 5px;
  padding: 20px;
  box-shadow: 0px 0px 10px rgba(0, 0, 0, 0.1);
  color: white;
}

h1 {
  text-align: center;
  margin-bottom: 20px;
  font-size: 50px;
  font-weight: bold;
  color: #dd5239;
  font-family: 'Orbitron', 'sans-serif';
  margin-top: 6%;
}

label {
  display: block;
  font-weight: bold;
  margin-bottom: 5px;
  font-size: 20px;
}

input[type='text'],
input[type='email'],
input[type='number'],
input[type='password'] {
  display: block;
  width: 100%;
  padding: 10px;
  border: 1px solid #605c5c;
  border-radius: 3px;
  margin-bottom: 20px;
  box-sizing: border-box;
  background-color: #20202089 !important;
  font-size: 15px !important;
}

input[type='submit'] {
  background-color: #3498db;
  color: #fff;
  padding: 5px 10px;
  border: none;
  border-radius: 3px;
  cursor: pointer;
  font-size: 18px;
  margin-top: 30px;
}

input[type='submit']:hover {
  background-color: #2980b9;
}

input[type='submit']:active {
  transform: translateY(2px);
}

.my-email {
  margin-bottom: 20px;
}

.my-clickreg {
  position: absolute;
  right: 20px;
  bottom: 30px;
  font-size: 14px;
  border-bottom: 1px solid #fff;
}

.my-clicklogin {
  color: rgb(118, 114, 114);
  border-bottom: 1px solid rgb(118, 114, 114);
  font-size: 19px;
  width: 500px;
  margin: 30px auto;
}
.my-clickreg:hover {
  color: #529aca;
  border-bottom: 1px solid #2980b9;
}
.my-clickreset:hover {
  color: #529aca;
  border-bottom: 1px solid #2980b9;
}

// css of notification box
/deep/ .el-message .el-message--warning {
  position: fixed !important;
  left: 80% !important;
}

/deep/ #message_4 {
  position: fixed !important;
  left: 80% !important;
}
</style>
