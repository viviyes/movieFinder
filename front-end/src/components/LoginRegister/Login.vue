<template>
  <div>
    <h1 class="search-title">Login In MARSEE</h1>
    <div id="wrapper">
      <form>
        <label for="email">Email:</label>
        <input type="email" id="email" name="email" v-model="logform.email" required />

        <label for="password">Password:</label>
        <input type="password" id="password" name="password" v-model="logform.password" required />

        <input type="submit" value="Submit" @click.prevent="submitLogin" />
        <router-link
          to="/logindefault/register"
          class="my-clickreg"
        >Not have an account? Click to register</router-link>
      </form>
    </div>
    <div class="my-clickreset">
      <router-link
        to="/logindefault/checkemail"
      >Forget your password? Click here to reset your password</router-link>
    </div>
  </div>
</template>

<script>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { ElNotification } from 'element-plus'
import { useStore } from 'vuex'

export default {
  setup() {
    const store = useStore()

    const logform = reactive({
      email: '',
      password: '',
    })

    const router = useRouter()
    const result = ref(null) 
    const submitLogin = async () => {
      if (logform.email == '' || logform.password == '') {
        ElNotification({
            title: 'Warning',
            message: 'You have to submit both email and password!',
            type: 'warning',
          })
      } else {
        try {
          const response = await axios.post('/moapi/user_auth/login', {
            email: logform.email,
            password: logform.password,
          })
          if (response.status == 201) {
            ElNotification({
              title: 'Error',
              message: 'Login failed, the email or the password is wrong.',
              type: 'error',
            })
            return
          }
          result.value = response.data
          console.log('This is the alue of result', result.value)
          ElNotification({
            title: 'Success',
            message: 'Log in success!',
            type: 'success',
          })

          if (result.value.token) {
            console.log('ready to go to userinfo page')
            localStorage.setItem('user', JSON.stringify(result.value.user))
            localStorage.setItem('username', result.value.user.user_name)
            localStorage.setItem(
              'register_time',
              result.value.user.register_time
            )
            store.commit('updateLogin', true)
            router.push({ path: '/userinfo' })
          }
        } catch (error) {
          console.error(error)
        }
      }
    }

    return {
      logform,
      submitLogin,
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
  background-color: #20202089;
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

.my-clickreg {
  position: absolute;
  right: 20px;
  bottom: 30px;
  font-size: 14px;
  border-bottom: 1px solid #fff;
}
.my-clickreset {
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
</style>