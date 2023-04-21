<template>
  <div class="title">Here show your Banned List</div>

  <div class="bannedList">
    <el-scrollbar height="450px">
      <ul>
        <li v-for="(ban, index) in bannedList" :key="index">
          <span class="content">
            <img class="image" :src="ban.image_url" alt />
            <span class="user_name">{{ban.user_name}}</span>

            <span class="remove" @click="removeBan(index, ban.id)">Remove</span>
          </span>
        </li>
      </ul>
    </el-scrollbar>
  </div>
</template>


<script>
import axios from 'axios'
import { ref, onMounted } from 'vue'
import { ElNotification } from 'element-plus'


export default {
  setup() {
    const bannedList = ref([])
    let user = JSON.parse(localStorage.getItem('user'))

    const removeBan = (index, banId) => {
      try {
        axios
          .get(
            '/moapi/comment/delete_banned_list' +
              `?user_id=` +
              user.id +
              `&banned_user_id=` +
              banId
          )
          .then((result) => {
            bannedList.value.splice(index, 1)
            if (result.data.message == 'success') {
              ElNotification({
                title: 'Remove Success',
                message: 'You have removed the banned user from banned list!',
                type: 'success',
              })
            }
          })
      } catch (error) {
        console.error(error)
      }
    }

    onMounted(() => {
      axios
        .get('/moapi/comment/show_banned_list' + `?user_id=` + user.id)
        .then((result) => {
          result.data.user_list.forEach((element) => {
            bannedList.value.push(element)
          })
        })
    })

    return {
      bannedList,
      removeBan,
    }
  },
}
</script>

<style lang="less" scoped>
.title {
  margin-left: 60px;
  margin-right: 30%;
  padding-top: 6%;
  font-size: 30px;
  font-family: 'Raleway', 'sans-serif';
  color: #c6c6cd;
}

.bannedList {
  width: 90%;
  margin: auto;
  margin-top: 20px;
  li {
    position: relative;
    display: flex;
    align-items: center;
    height: 50px;
    margin: 10px;
    text-align: center;
    border-radius: 4px;
  }
}
.content {
  display: flex;
  align-items: center;
}
.image {
  width: 50px;
  height: 50px;
  border-radius: 50%;
}
.user_name {
  margin-left: 30px;
  color: white;
  font-size: 23px;
}
.remove {
  display: none;
  position: absolute;
  top: 12px;
  right: 15px;
  color: rgb(188, 183, 183);
  font-size: 18px;
}
li:hover .remove {
  display: block;
  cursor: pointer;
}
.remove:hover {
  color: white;
}
</style>