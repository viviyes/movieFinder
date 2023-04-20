<template>
  <div>
    <h1 class="search-title">Reset Your Password</h1>
    <div id="wrapper">
      <form>
        <label for="password">New Password:</label>
        <input type="password" id="password" name="password" required />

        <!-- <label for="password">Comfirm Password:</label>
        <input type="password" id="password" name="password" required /> -->

        <input type="submit" value="Submit" />
      </form>
    </div>
    <div class="my-backtoLogin">
      <router-link
        to="/logindefault/login"
      >Have remebered your password? Go back to login page</router-link>
    </div>
  </div>
</template>

<script>
export default {}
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
  margin-bottom: 0;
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
  //   background-color: #3498dba8;
  //   background-color: #81444b;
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

.my-backtoLogin {
  //   text-align: center;
  //   background-color: #fff;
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