<template>
  <div>
    <h1 class="search-title">Register In MARSEE</h1>
    <div id="wrapper">
      <form>
        <label for="username">Username:</label>
        <input type="text" id="username" name="username" required />

        <label for="email">Email:</label>
        <input type="email" id="email" name="email" required />

        <label for="password">Password:</label>
        <input type="password" id="password" name="password" required />

        <label for="password">Comfirm Password:</label>
        <input type="password" id="password" name="password" required />

        <input type="submit" value="Submit" />
      </form>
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
  font-family: "Raleway", "sans-serif";
}
#wrapper {
  margin: 50px auto;
  width: 500px;
  background-color: #3c3b3a;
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
  font-family: "Orbitron", "sans-serif";
  margin-top: 6%;
}

label {
  display: block;
  font-weight: bold;
  margin-bottom: 5px;
}

input[type='text'],
input[type='email'],
input[type='password'] {
  display: block;
  width: 100%;
  padding: 10px;
  border: 1px dashed #ccc;
  border-radius: 3px;
  margin-bottom: 20px;
  box-sizing: border-box;
  background-color: #777272;
}

input[type='submit'] {
  background-color: #3498db;
  color: #fff;
  padding: 10px 20px;
  border: none;
  border-radius: 3px;
  cursor: pointer;
}

input[type='submit']:hover {
  background-color: #2980b9;
}
</style>