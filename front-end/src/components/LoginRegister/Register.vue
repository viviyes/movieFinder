<template>
  <div>
    <h1 class="search-title">Register In MARSEE</h1>
    <div id="wrapper">
      <form @submit.prevent="submitForm">
        <label for="username">Username:</label>
        <input
          autocomplete="off"
          type="text"
          id="username"
          name="username"
          v-model="regform.username"
          placeholder="Required"
          required
        />

        <label for="email">Email Address:</label>
        <input
          autocomplete="off"
          type="email"
          id="email"
          name="email"
          v-model="regform.email"
          placeholder="Required"
          required
        />

        <label for="phone">Phone Number:</label>
        <input
          autocomplete="off"
          type="number"
          id="number"
          name="number"
          v-model="regform.phone"
          placeholder="Optional"
          required
        />

        <label for="password">Password:</label>
        <input
          autocomplete="off"
          type="password"
          id="password"
          name="password"
          v-model="regform.password"
          placeholder="Required"
          required
        />

        <label for="confirmPassword">Comfirm Password:</label>
        <input
          autocomplete="off"
          type="password"
          id="confirmPassword"
          name="confirmPassword"
          v-model="regform.confirmPassword"
          placeholder="Required"
          required
        />

        <!-- question part -->
        <form>
          <!-- This is the question 1 part -->
          <label for="question1">Question 1:</label>
          <el-select
            v-model="value1"
            class="m-2"
            placeholder="Choose your security questions"
            size="large"
          >
            <el-option
              v-for="item in options"
              :key="item.value"
              :label="item.label"
              :value="item.label"
            />
          </el-select>
          <input
            autocomplete="off"
            type="text"
            id="text"
            name="text"
            placeholder="Input your answer here"
            v-model="quesform.answer1"
            required
          />

          <!-- This is the question 2 part -->
          <label for="question2">Question 2:</label>
          <el-select
            v-model="value2"
            class="m-2"
            placeholder="Choose your security questions"
            size="large"
          >
            <el-option
              v-for="item in options"
              :key="item.value"
              :label="item.label"
              :value="item.label"
            />
          </el-select>
          <input
            autocomplete="off"
            type="text"
            id="text"
            name="text"
            placeholder="Input your answer here"
            v-model="quesform.answer2"
            required
          />

          <!-- This is the question 3 part -->
          <label for="question3">Question 3:</label>
          <el-select
            v-model="value3"
            id="question1"
            class="m-2"
            placeholder="Choose your security questions"
            size="large"
          >
            <el-option
              v-for="item in options"
              :key="item.value"
              :label="item.label"
              :value="item.label"
            />
          </el-select>
          <input
            autocomplete="off"
            type="text"
            id="text"
            name="text"
            placeholder="Input your answer here"
            v-model="quesform.answer3"
            required
          />
        </form>
        <!-- submit btn -->
        <input type="submit" value="Submit" @click.prevent="submitRegister" />
        <router-link
          to="/logindefault/login"
          class="my-clicklogin"
        >Already have an account? Click here to Login</router-link>
      </form>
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
    const regform = reactive({
      username: '',
      email: '',
      phone: '',
      password: '',
      confirmPassword: '',
    })

    const result = ref(null) 

    const router = useRouter()

    // 问题部分
    const value1 = ref('')
    const value2 = ref('')
    const value3 = ref('')
    const options = [
      {
        value: 'Option1',
        label: 'What is your favirite song?',
      },
      {
        value: 'Option2',
        label: 'When is your birthday?',
      },
      {
        value: 'Option4',
        label: 'What is the name of your first primary school?',
      },
      {
        value: 'Option5',
        label: 'What is the name of your first pet?',
      },
      {
        value: 'Option6',
        label: 'When is your wedding anniversary?',
      },
    ]
    const quesform = reactive({
      answer1: '',
      answer2: '',
      answer3: '',
    })

    const submitRegister = async () => {
      if (
        regform.username &&
        regform.password &&
        regform.confirmPassword &&
        regform.email &&
        value1.value &&
        value2.value &&
        value3.value &&
        quesform.answer1 &&
        quesform.answer2 &&
        quesform.answer3
      ) {
        if (regform.password != regform.confirmPassword) {
          ElNotification({
            title: 'Warning',
            message: 'Confirm password is not matching!',
            type: 'warning',
          })
          return
        }
        try {
          console.log('question_1', value1.value)
          const response = await axios.post('/moapi/user_auth/register', {
            user_name: regform.username,
            email: regform.email,
            phone_num: regform.phone,
            image_url: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR4N8UDCJp2JUfPzX4slJ7JV-DQ0MUgougIPg&usqp=CAU',
            password: regform.password,
            question_1: value1.value,
            question_2: value2.value,
            question_3: value3.value,
            answer_1: quesform.answer1,
            answer_2: quesform.answer2,
            answer_3: quesform.answer3,
          })

          result.value = response.data
          if (result.value.message == 'success') {
            console.log('注册成功')
            ElNotification({
              title: 'Congratulations!',
              message: 'Register the account success!',
              type: 'success',
            })

            // go to home page
            router.push({ path: '/logindefault/login' })
          } else if (response.status == 201) {
            console.log(555)
            ElNotification({
              title: 'Warning',
              message: 'This email has existed!',
              type: 'warning',
            })
          } 
        } catch (error) {
          console.error(error)
          ElNotification({
            title: 'Error',
            type: 'error',
          })
        }
      } else {
        ElNotification({
          title: 'Warning',
          message: 'Only phone number is optional !',
          type: 'warning',
        })
      }
    }
    return {
      regform,
      quesform,
      submitRegister,
      result,
      value1,
      value2,
      value3,
      options,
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
  font-size: 18px;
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
  background-color: #20202089;
  background-color: #20202089;
  font-size: 15px !important;
}

input:focus::placeholder {
  color: transparent;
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
.my-clicklogin {
  position: absolute;
  bottom: 25px;
  right: 30px;
  font-size: 14px;
  border-bottom: 1px solid #fff;
}
.my-clicklogin:hover {
  color: #529aca;
  border-bottom: 1px solid #2980b9;
}

// question part start
/deep/ .el-input__wrapper {
  width: 460px;
  background-color: #20202089;
}
/deep/ .el-input__inner {
  color: white;
  font-weight: 600;
}
</style>