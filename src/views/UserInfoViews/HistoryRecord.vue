


<template>
  <div class="PopularmovCom">
    <h1 class="title">History Record</h1>

    <div class="movSimilar">
      <el-scrollbar class="my-similarpart">
        <ul class="scrollbar-flex-content m-auto flex-auto grid grid-cols-1 sm:grid-cols-3 gap-3">
          <li
            v-for="(history,index) in historyList"
            :key="index"
            class="my-items scrollbar-demo-item2 flex-col"
          >
            <!-- 图片和口罩div -->
            <div class="maskimg">
              <div class="my-mask-father">
                <div class="my-mask">
                  <ul class="remoandSee">
                    <li @click="removeItem(index, history.movie.id)" class="remove">Remove</li>
                    <li>{{history.watch_time}}</li>
                    <li @click="toDetail(history.movie.id)" class="seeDetail">See Details</li>
                  </ul>
                </div>
              </div>

              <!-- class="my-img hover:opacity-75 transition ease-in-out" -->
              <img :src="history.movie.image" class="my-img" alt />
            </div>

            <!-- 电影标题div -->
            <div class="my-similar-div mt-5">
              <span class="text-white text-4xl mx-3 float-left my-similar-title">{{history.movie.title}}</span>
              <span class="text-3xl mx-3 mr-5 float-right text-yellow-400">{{history.movie.imDbRating}}</span>
            </div>
          </li>
        </ul>
      </el-scrollbar>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'
import { ElNotification } from 'element-plus'


export default {
  name: 'PopularmovCom',
  setup() {
    let user = JSON.parse(localStorage.getItem('user'))
    const movieId = ref('')


    const historyList = ref([])

    onMounted(() => {
      console.log('打印一下movieid',movieId.value);
      // 这是连接展示history的api
      axios
        .get('/moapi/user_edit/show_history' + `?user_id=` + user.id)
        .then((result) => {
          console.log('这是show history的result', result)
          result.data.movies.forEach((element) => {
            historyList.value.push(element)
          })
        })

      console.log('这是history List的value', historyList.value)
    })


    // 这是把电影移出历史记录的点击事件
    const removeItem = (index, movie_id) => {
      historyList.value.splice(index, 1) // 在 setup 函数内部操作响应式数据
      console.log('打印当前电影的id',movie_id);
      try {
        axios
          .get(
            '/moapi/user_edit/delete_history' +
              `?user_id=` +
              user.id +
              `&movie_id=` +
              movie_id
          )
          .then((result) => {
            console.log(result.data.message)
            if (result.data.message == 'success') {
              ElNotification({
                title: ' Remove Success',
                message: 'Remove from history success!',
                type: 'success',
              })
            }
          })
      } catch (error) {
        console.error(error)
      }
    }


    const router = useRouter()
    function toDetail(id) {
      console.log('loggggg', id)
      router.push({
        name: 'movdetail',
        params: { id: id },
      })
    }
    return {
      toDetail,
      removeItem,
      historyList,
    }
  },
}
</script>

<style lang="less" scoped>
.PopularmovCom {
  // width: 95%;
  width: 95%;
  height: 95%;
  margin: auto;
  // background-color: pink;
  padding-top: 15px;
}
.title {
  margin-bottom: 20px;
  font-size: 30px;
  font-weight: 600;
  font-family: 'Raleway', 'sans-serif';
  color: #c6c6cd;
}
img {
  height: 430px;
  width: 280px;
}
.my-similar-title {
  width: 70%;
  overflow: hidden; /* 隐藏容器溢出内容 */
  display: -webkit-box; /* 将容器设置为块级弹性容器 */
  -webkit-box-orient: vertical; /* 设置块级容器的方向为垂直方向 */
  -webkit-line-clamp: 2; /* 显示两行文本 */
}

// 小窗口内滚动条部分
.my-similarpart {
  height: 500px;
  // background-color: blue;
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
  width: 100%;
  height: auto;
  max-height: 500px;
}

.remove:hover {
  color: #d9a24e;
}

.seeDetail:hover {
  color: #d9a24e;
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
</style>