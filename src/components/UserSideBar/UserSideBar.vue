<template>
  <div class="left-sidebar">
    <ul class="sidebar-buttons">
      <li class="setting-button">
        <router-link to="/currentUserInf">
          <div class="icon-user">
            <svg
              t="1678740416258"
              class="icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="2771"
              width="50"
              height="50"
            >
              <path
                d="M582.944 617.232a98.256 98.256 0 0 1-57.008-89.2v-36.4a98.24 98.24 0 1 1 196.496 0v36.4a98.24 98.24 0 0 1-54.576 88.032c102.608 22.976 149.184 130.544 149.184 162.912v20.512a16 16 0 0 1-16 16H454.608a16 16 0 0 1-16-16v-20.384c0-31.92 45.12-136.64 144.336-161.872zM753.392 421.44a16 16 0 0 1-16-16V256H240v519.648h138.08a16 16 0 0 1 16 16v16a16 16 0 0 1-16 16H208a16 16 0 0 1-16-16V224a16 16 0 0 1 16-16h561.392a16 16 0 0 1 16 16v181.44a16 16 0 0 1-16 16h-16z m-465.04 35.6v-16a16 16 0 0 1 16-16h68.16a16 16 0 0 1 16 16v16a16 16 0 0 1-16 16h-68.16a16 16 0 0 1-16-16z m0-105.728v-16a16 16 0 0 1 16-16h212.864a16 16 0 0 1 16 16v16a16 16 0 0 1-16 16H304.352a16 16 0 0 1-16-16z m446.144 361.104c-27.872-33.536-63.472-52.704-106.672-52.704-43.2 0-78.8 19.184-106.656 52.72-15.344 18.464-26.896 40.752-31.872 55.056H766.4c-4.96-14.272-16.544-36.592-31.904-55.072z m-110.304-271.024a50.24 50.24 0 0 0-50.24 50.24v36.4a50.24 50.24 0 1 0 100.48 0v-36.4a50.24 50.24 0 0 0-50.24-50.24z"
                fill="#dd5239"
                p-id="2772"
              />
            </svg>
          </div>
          <div class="word-user" tabindex="1">User-Information</div>
        </router-link>
      </li>

      <li class="setting-button">
        <router-link to="/modifyInfo">
          <div class="icon-user">
            <svg
              t="1679085744001"
              class="icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="3969"
              width="42"
              height="42"
            >
              <path
                d="M482.88 112l-17.28 90.688-20.64 4.512a309.696 309.696 0 0 0-99.776 41.088l-18.688 11.84-73.28-55.04-44.64 44.64 51.904 76.416-11.392 17.76a310.016 310.016 0 0 0-41.568 99.584l-4.8 21.6-90.72 12.896v63.104l90.688 17.312 4.512 20.64a309.984 309.984 0 0 0 41.088 99.776l11.84 18.688-55.04 73.28 44.64 44.64 76.416-51.904 17.76 11.392a310.016 310.016 0 0 0 99.584 41.568l21.6 4.8 12.896 90.72h63.104l17.312-90.688 20.64-4.512a309.984 309.984 0 0 0 99.776-41.088l18.688-11.84 73.28 55.04 44.64-44.64-51.904-76.416 11.392-17.76a310.016 310.016 0 0 0 41.568-99.584l4.8-21.6 90.72-12.896V482.88l-90.688-17.312-4.512-20.64a309.984 309.984 0 0 0-41.088-99.776l-11.84-18.688 55.04-73.28-44.64-44.64-76.416 51.904-17.76-11.392a310.144 310.144 0 0 0-99.584-41.568l-21.6-4.8-12.896-90.72H482.88zM410.56 149.856l19.424-101.856h171.584l14.624 102.624c28 8.064 54.848 19.328 80.128 33.568l85.792-58.304 121.344 121.344-62.272 82.88c14.08 25.408 25.152 52.352 32.96 80.416l101.888 19.424v171.584l-102.624 14.624a373.92 373.92 0 0 1-33.568 80.128l58.304 85.792-121.344 121.344-82.88-62.272c-25.408 14.08-52.352 25.152-80.416 32.96l-19.424 101.888h-171.584l-14.624-102.624a373.92 373.92 0 0 1-80.128-33.568L241.92 898.112l-121.344-121.344 62.272-82.88a373.824 373.824 0 0 1-32.96-80.416L48 594.048v-171.584l102.624-14.624c8.064-27.968 19.328-54.848 33.568-80.128L125.888 241.92l121.344-121.344 82.88 62.272a373.856 373.856 0 0 1 80.416-32.96z"
                fill="#dd5239"
                p-id="3970"
              />
              <path
                d="M512 704a192 192 0 1 1 0-384 192 192 0 0 1 0 384z m0-64a128 128 0 1 0 0-256 128 128 0 0 0 0 256z"
                fill="#dd5239"
                p-id="3971"
              />
            </svg>
          </div>
          <div class="word-user" tabindex="2">Modify-Information</div>
        </router-link>
      </li>

      <li class="setting-button">
        <router-link to="/historyRecord">
          <div class="icon-user">
            <svg
              t="1678746188255"
              class="icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="4800"
              width="40"
              height="40"
            >
              <path
                d="M469.333333 298.666667 469.333333 516.693333 670.293333 635.733333 704 581.12 533.333333 480 533.333333 298.666667M533.333333 85.333333C382.72 85.333333 252.16 167.253333 182.186667 288.853333L85.333333 192 85.333333 469.333333 362.666667 469.333333 245.333333 352C296.96 244.48 405.333333 170.666667 533.333333 170.666667 709.973333 170.666667 853.333333 314.026667 853.333333 490.666667 853.333333 667.306667 709.973333 810.666667 533.333333 810.666667 393.813333 810.666667 276.053333 721.493333 232.106667 597.333333L142.506667 597.333333C189.44 769.28 346.026667 896 533.333333 896 756.906667 896 938.666667 714.666667 938.666667 490.666667 938.666667 266.666667 757.333333 85.333333 533.333333 85.333333Z"
                p-id="4801"
                fill="#dd5239"
              />
            </svg>
          </div>
          <div class="word-user" tabindex="3">History-Record</div>
        </router-link>
      </li>

      <li class="setting-button">
        <router-link to="/myCollection">
          <div class="icon-user">
            <svg
              t="1679085354522"
              class="icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="2782"
              width="40"
              height="40"
            >
              <path
                d="M512 720.416l232.096 171.904a19.2 19.2 0 0 0 16.864 2.88c9.536-2.88 14.592-12.224 11.84-20.864l-88.96-281.6 237.344-176.96a16.48 16.48 0 0 0 6.816-13.152c0-9.152-7.904-16.928-18.112-16.96l-292-0.448-88.48-277.12a17.568 17.568 0 0 0-11.776-11.264c-9.856-2.976-20.16 2.304-23.04 11.264l-88.48 277.12-292 0.48a18.624 18.624 0 0 0-14.624 6.944 16.096 16.096 0 0 0 3.328 23.136l237.376 176.96-88.992 281.6a15.904 15.904 0 0 0 2.72 14.688c6.048 7.744 17.856 9.312 25.984 3.296L512 720.416z m-194.016 223.36a83.008 83.008 0 0 1-114.56-15.424 79.904 79.904 0 0 1-13.28-73.28l75.296-238.24-200.864-149.76a80.096 80.096 0 0 1-15.424-113.92 82.624 82.624 0 0 1 64.864-31.456l245.312-0.384 74.304-232.672c13.6-42.56 59.52-66.112 102.56-53.024A81.536 81.536 0 0 1 590.4 88.64l74.304 232.64 245.312 0.416c45.184 0.064 82.08 36.16 82.016 81.024a80.48 80.48 0 0 1-32.576 64.352l-200.864 149.76 75.296 238.24c13.568 42.976-11.072 88.352-54.496 101.408a83.2 83.2 0 0 1-73.344-12.736L512 800.064l-194.016 143.68z"
                fill="#dd5239"
                p-id="2783"
              />
            </svg>
          </div>
          <div class="word-user" tabindex="4">My-WishList</div>
        </router-link>
      </li>

      <li class="setting-button">
        <router-link to="/bannedList">
          <div class="icon-user">
            <svg
              t="1678797178588"
              class="icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="2771"
              width="35"
              height="35"
            >
              <path
                d="M199.04 289.472a384 384 0 0 0 535.488 535.488L198.976 289.536zM289.408 199.04l535.552 535.552A384 384 0 0 0 289.536 199.04zM512 1024A512 512 0 1 1 512 0a512 512 0 0 1 0 1024z"
                fill="#dd5239"
                p-id="2772"
              />
            </svg>
          </div>
          <div class="word-user" tabindex="5">Banned-List</div>
        </router-link>
      </li>

      <router-link to="/">
        <!-- <el-button class="search-button my-back" type="primary" color="#1d1d1d">Back</el-button> -->
        <div class="sidebar-btn">
          <p class="btn-text">Back</p>
        </div>
      </router-link>

      <div class="sidebar-btn" @click="logOff">
        <p class="btn-text">Log Off</p>
      </div>

      <div class="sidebar-btn" @click="dialogVisible = true">
        <p class="btn-text">Unsubscribe</p>
      </div>

      <!-- this is the dialog part -->
      <el-dialog v-model="dialogVisible" title="Notice" width="30%" :before-close="handleClose">
        <span class="dia-span">Are you sure you want to unsubscribe your account?</span>
        <template #footer>
          <span class="dialog-footer">
            <el-button @click="dialogVisible = false">Cancel</el-button>
            <el-button type="primary" @click="confirm">Confirm</el-button>
          </span>
        </template>
      </el-dialog>
    </ul>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { ElNotification } from 'element-plus'
import { ElMessageBox } from 'element-plus'
import { useStore } from 'vuex';

export default {
  setup() {
    const store = useStore();

    const router = useRouter()
    const dialogVisible = ref(false)
    let user = JSON.parse(localStorage.getItem('user'))

    // this is the function of logOff
    function logOff() {
      localStorage.removeItem('username')
      localStorage.removeItem('user')
      store.commit('updateLogin', false);

      console.log('logoff方法实现了')
      ElNotification({
        title: 'Log off',
        message: 'You have log off the account.',
        type: 'info',
      })
      // router.push({
      //   path: '/logindefault',
      // })
      // window.location.reload(true);
      router.replace({ path: '/logindefault' }).catch(() => {})
    }

    // this is the function of unsubscribe
    const handleClose = (done) => {
      ElMessageBox.confirm('Are you sure to close this dialog?')
        .then(() => {
          done()
        })
        .catch(() => {
          // catch error
        })
    }
    function confirm() {
      axios
        .get('/moapi/user_auth/cancel_user' + `?user_id=` + user.id)
        .then((result) => {
          console.log('这是确认删除的result', result)
          dialogVisible.value = false
          localStorage.removeItem('username')
          localStorage.removeItem('user')
          store.commit('updateLogin', false);

          if (result.data.message == 'success') {
            ElNotification({
              title: 'unsubscribe Success',
              message: 'You have unsubscribed your account!',
              type: 'success',
            })
          }
          router.replace({ path: '/logindefault' }).catch(() => {})
        })
    }

    return {
      logOff,
      dialogVisible,
      handleClose,
      confirm,
    }
  },
}
</script>

<style lang="less" scoped>
@import url('https://fonts.googleapis.com/css2?family=Orbitron');

.left-sidebar {
  top: 530px;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  background-color: #3d3f41;
  height: 600px;
  width: 30%;
  z-index: 3;
  text-align: center;

  .sidebar-buttons li {
    display: inline-block;
    width: 80%;
    height: 50px;
    line-height: 50px;
    // background-color: pink;
    margin-top: 30px;
    border-bottom-color: #515151;
    border-bottom-style: solid;
    border-bottom-width: 3px;
  }

  .icon-user {
    float: left;
  }

  .word-user {
    font-family: 'Orbitron', 'sans-serif';
    color: white;
    font-size: 17px;
  }

  .word-user:hover {
    font-family: 'Orbitron', 'sans-serif';
    color: #dd5239;
    font-size: 17px;
  }

  .separator {
    margin-left: -2px;
    margin-top: -5px;
  }

  .wishlist-button {
    margin-top: -22px;
  }

  .setting-button {
    color: white;
  }
}

.sidebar-btn {
  display: inline-block;
  width: 70%;
  height: 40px;
  line-height: 40px;
  font-size: 20px;
  color: #dd5239;
  font-family: 'Orbitron', 'sans-serif';
  background-color: #1d1d1d !important;
  border: 1px #dd5239 dashed;
  margin: auto;
  margin-top: 20px;
}

.sidebar-btn:hover .btn-text {
  cursor: pointer;
  transform: scale(1.2);
  transition: transform 0.3s ease-in-out;
}

.sidebar-btn:active {
  transform: translateY(2px);
}

.unsubscribe {
  font-size: 20px;
  color: #dd5239;
  font-family: 'Orbitron', 'sans-serif';
}

// this is the dialog part
/deep/ .el-dialog {
  background-color: rgba(85, 83, 83, 0.789);
}
/deep/ .el-dialog__title {
  color: rgb(215, 215, 215);
  font-size: 35px;
  font-weight: 600;
}
/deep/ .el-button {
  color: white;
}
.el-button:hover {
  color: rgb(5, 41, 77);
}
/deep/ .el-message-box {
  background-color: rgba(85, 83, 83, 0.622) !important;
}
.dia-span {
  font-size: 30px;
  color: rgb(215, 215, 215);
}
</style>
