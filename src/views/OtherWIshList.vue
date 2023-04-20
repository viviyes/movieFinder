<template>
  <div class="background">
    <div class="image-mars">
      <div class="user">
        <img :src="avatar" class="avatar" />
        <div class="user-name">{{user_name}}</div>
      </div>
    </div>
    <div class="views">
      <div class="child">
        <div class="PopularmovCom">
          <h1 class="title">Wish List</h1>

          <div class="movSimilar">
            <el-scrollbar class="my-similarpart">
              <ul
                class="my-ul scrollbar-flex-content m-auto flex-auto grid grid-cols-1 sm:grid-cols-4 gap-4"
              >
                <li
                  v-for="(collection,index) in Collections"
                  :key="index"
                  class="my-items scrollbar-demo-item2 flex-col"
                >
                  <!-- 图片和口罩div -->
                  <div class="maskimg">
                    <div class="my-mask-father">
                      <div class="my-mask">
                        <ul class="remoandSee">
                          <li @click="toDetail(collection.id)" class="seeDetail">See Details</li>
                        </ul>
                      </div>
                    </div>

                    <!-- class="my-img hover:opacity-75 transition ease-in-out" -->
                    <img :src="collection.image" class="my-img" alt />
                  </div>

                  <!-- 电影标题div -->
                  <div class="my-similar-div mt-5">
                    <span
                      class="text-white text-4xl mx-3 float-left my-similar-title"
                    >{{collection.title}}</span>
                    <span
                      class="text-3xl mx-3 mr-5 float-right text-yellow-400"
                    >{{collection.imDbRating}}</span>
                  </div>
                </li>
              </ul>
            </el-scrollbar>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios'
import { useRouter } from 'vue-router'
import { ref, onMounted } from 'vue'

export default {
  name: 'OtherWishList',
  setup() {
    const Collections = ref([])
    const commentUserId = ref('')
    const avatar = ref('')
    const user_name = ref('')

    const router = useRouter()
    function toDetail(id) {
      console.log('loggggg', id)
      router.push({
        name: 'movdetail',
        params: { id: id },
      })
    }


    onMounted(() => {
      // 这是展示wish list的api
      const $router = useRouter()
      commentUserId.value = $router.currentRoute.value.params.id
      console.log(commentUserId.value);
      axios
        .get('/moapi/user_edit/show_liked_list' + `?user_id=` + commentUserId.value)
        .then((result) => {
          console.log('这是展示wish list的result', result)
          result.data.movies.forEach((element) => {
            Collections.value.unshift(element)
          })
          avatar.value = result.data.image_url
          user_name.value = result.data.user_name

          console.log('这是Collections list的value', Collections.value)
        })
    })

    return {
      Collections,
      toDetail,
      commentUserId,
      avatar,
      user_name,
    }
  },
}
</script>

<style lang="less" scoped>
@import url('https://fonts.googleapis.com/css2?family=Raleway');

.background {
  width: 85%;
  margin: 3% auto;
}
.image-mars {
  display: flex;
  justify-content: center;
  width: 100%;
  height: 400px;
  background-color: blue;
  background: url(../static/UserSideBar/MarsBackground2.png) no-repeat;
  background-size: cover;
}
.user {
  width: 50%;
  //   background-color: purple;
  text-align: center;
  margin: auto;
}
.avatar {
  width: 178px;
  height: 178px;
  display: block;
  width: 150px;
  height: 150px;
  margin: 3% auto;
  border-radius: 6px;
  cursor: pointer;
  position: relative;
  overflow: hidden;
}
.user-name {
  font-size: 20px;
  font-weight: bold;
  color: white;
  font-family: 'Orbitron', 'sans-serif';
  // background-color: pink;
  margin: 10px auto;
}

.views {
  margin-top: 1%;
}

.child {
  height: 650px;
  background-color: #3d3f41;
}

.title {
  margin: 20px 0 0 10px;
  font-size: 30px;
  font-weight: 600;
  font-family: 'Raleway', 'sans-serif';
  color: #c6c6cd;
}

// img {
//   height: 350px;
//   width: 280px;
// }
.my-similar-title {
  width: 70%;
  overflow: hidden; /* 隐藏容器溢出内容 */
  display: -webkit-box; /* 将容器设置为块级弹性容器 */
  -webkit-box-orient: vertical; /* 设置块级容器的方向为垂直方向 */
  -webkit-line-clamp: 2; /* 显示两行文本 */
}

// 小窗口内滚动条部分
.my-similarpart {
  height: 600px;
//   background-color: blue;
}
.my-ul {
    margin: auto;
    // background-color: purple;
    padding-left: 7px;
    padding-right: 7px;
    padding-top: 10px;
    width: 1100px;
}

.maskimg {
  position: relative;
  width: 100%;
  height: auto;
}
.my-mask-father {
  display: none;
}
.maskimg:hover .my-mask-father {
  display: block !important;
  z-index: 999;
}
.my-mask {
  position: absolute;
  display: none;
  display: flex;
  flex-direction: column;
  justify-content: center;
  left: 0;
  top: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.8);
}
.remoandSee {
  color: white;
  font-size: 28px;
  font-weight: 600;
  text-align: center;
  li {
    margin-top: 30px;
    cursor: pointer;
  }
}
.my-img {
  height: 325px;
  width: 300px;
}
/deep/ .el-scrollbar__bar {
  width: 13px;
}
/deep/ .el-scrollbar__thumb {
  // height: 100px !important;
  width: 500px !important;
  background-color: white; /* 设置轨道背景色 */
  // margin-top: 10px;
}

.seeDetail:hover {
  color: #d9a24e;
}
</style>