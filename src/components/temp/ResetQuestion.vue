<template>
  <div>
    <h1 class="search-title">Answer the Security question</h1>
    <div id="wrapper">
      <form>
        <!-- 这里是question1的区域 -->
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
            :value="item.value"
          />
        </el-select>
        <input type="text" id="text" name="text" placeholder="Input your answer here" required />

        <!-- 这里是question2的区域 -->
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
            :value="item.value"
          />
        </el-select>
        <input type="text" id="text" name="text" placeholder="Input your answer here" required />

        <!-- 这里是question3的区域 -->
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
            :value="item.value"
          />
        </el-select>
        <input type="text" id="text" name="text" placeholder="Input your answer here" required />
        <input type="submit" value="Submit" />
        <router-link
          to="/logindefault/login"
          class="my-clickreg"
        >Click here and go back to login page</router-link>
      </form>
    </div>
    <router-link to="/logindefault/resetpassword" class="my-clickreg">Click here to reset</router-link>
    <div class="my-clickreset"></div>
  </div>
</template>

<script>
import { ref } from 'vue'
export default {
  setup() {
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
        value: 'Option3',
        label: 'What is your first boyfriend/girfriend name?',
      },
      {
        value: 'Option4',
        label: 'What is the name of your first primary school?',
      },
      {
        value: 'Option5',
        label: 'When is your wedding anniversary?',
      },
    ]

    return {
      value1,
      value2,
      value3,
      options,
    }
  },
}
</script>



<style lang="less" scoped>
// Import the fonts from Google
@import url('https://fonts.googleapis.com/css2?family=Raleway');
@import url('https://fonts.googleapis.com/css2?family=Orbitron');

* {
  margin: 0;
  font-family: 'Raleway', 'sans-serif';
}
#wrapper {
  position: relative;
  margin: 50px auto;
  margin-bottom: 80px;
  width: 500px;
  // background-color: #3c3b3a;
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

/deep/ .el-input__wrapper {
  width: 460px;
  background-color: #20202089;
  //   border: 1px solid #2e2c2c;
}
/deep/ .el-input__inner {
  color: white;
  font-weight: 600;
}

input[type='text'] {
  display: block;
  width: 100%;
  padding: 10px;
  border: 1px solid #605c5c;
  border-radius: 3px;
  margin: 20px 0 50px 0;
  box-sizing: border-box;
  background-color: #20202089;
  font-size: 15px;
  color: white;
  //   font-weight: 600;
}

input[type='submit'] {
  background-color: #3498db;
  width: 150px;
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
.my-clickreg {
  //   float: right;
  position: absolute;
  right: 20px;
  bottom: 30px;
  font-size: 14px;
  border-bottom: 1px solid #fff;
}

.my-clickreg:hover {
  color: #529aca;
  border-bottom: 1px solid #2980b9;
}
</style>