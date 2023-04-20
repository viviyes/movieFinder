<template>
  <div class="background">
    <!-- 上方背景图部分 -->
    <div class="image-mars">
      <!-- :on-success="handleAvatarSuccess"
      :before-upload="beforeAvatarUpload"-->
      <!-- <img class="image-detail" src="../static/UserSideBar/MarsBackground2.png" /> -->
      <div class="user">
        <el-upload class="user-image" action :http-request="upload" :show-file-list="false">
          <img v-if="imageUrl" :src="imageUrl" class="avatar" />
          <i v-else class="el-icon-plus avatar-uploader-icon"></i>
        </el-upload>
        <div class="user-name">{{user.user_name}}</div>
      </div>
    </div>
    <div class="views">
      <UserSideBar></UserSideBar>
      <div class="child">
        <router-view />
      </div>
    </div>
  </div>
</template>

<script>
import UserSideBar from '../components/UserSideBar/UserSideBar'
import axios from 'axios'

export default {
  components: {
    UserSideBar,
  },
  created() {
    this.getuserInfo()
  },
  data() {
    return {
      imageUrl: '',
      user: {},
    }
  },
  methods: {
    // handleAvatarSuccess(res, file) {
    //   this.imageUrl = URL.createObjectURL(file.raw)
    // },
    // beforeAvatarUpload(file) {
    //   const isJPG = file.type === 'image/jpeg'
    //   const isLt2M = file.size / 1024 / 1024 < 2

    //   if (!isJPG) {
    //     this.$message.error('File format can only be the jpg')
    //   }
    //   if (!isLt2M) {
    //     this.$message.error('File can not bigger than 2MB')
    //   }
    //   return isJPG && isLt2M
    // },
    getuserInfo() {
      let user = JSON.parse(localStorage.getItem('user'))
      this.user = user
      this.imageUrl = user.image_url
      console.log(user)
    },
    upload(file) {
      const formData = new FormData()
      formData.append('smfile', file.file)
      try {
        axios
          .post('/uppic/api/v2/upload', formData, {
            headers: {
              'Content-Type': 'multipart/form-data',
              Authorization: 'P4vxtUnPZtdmPrK5Imw2KFTZ2JF2WOZM',
            },
          })
          .then((res) => {
            console.log(res.data.images)
            this.user.image_url = res.data.images
            localStorage.setItem('user', JSON.stringify(this.user))
            axios
              .put(
                `/moapi/user_edit/edit_image`,
                null, //要传的参数
                {
                  headers: {
                    user_id: this.user.id,
                    image_url: this.user.image_url,
                  },
                }
              )
              .then((res) => {
                this.imageUrl = this.user.image_url
                console.log('user', this.user.id)
              })
          })
      } catch {
        console.log('bad internet!');
      }
    },
  },
}
</script>

<style lang="less" scoped>
@import url('https://fonts.googleapis.com/css2?family=Raleway');

.background {
  // position: relative;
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
  // background-color: purple;
  text-align: center;
  margin: auto;
}
.user-image {
  width: 150px;
  height: 150px;
  margin: 3% auto;
  // border: 1px dashed #d9d9d9;
  border-radius: 6px;
  cursor: pointer;
  position: relative;
  overflow: hidden;
}

.views {
  margin-top: 1%;
  display: flex;
}

.user-name {
  font-size: 20px;
  font-weight: bold;
  color: white;
  font-family: 'Orbitron', 'sans-serif';
  // background-color: pink;
  margin: 10px auto;
}

.user-image:hover {
  border: 1px dashed #d9d9d9;
  // border-color: #409eff;
}

.avatar-uploader-icon {
  font-size: 28px;
  color: #8c939d;
  width: 178px;
  height: 178px;
  line-height: 178px;
  text-align: center;
}
.avatar {
  width: 178px;
  height: 178px;
  display: block;
}

.child {
  // margin-top: -1080px;
  margin-left: 2%;
  width: 70%;
  height: 600px;
  background-color: #3d3f41;
}
</style>