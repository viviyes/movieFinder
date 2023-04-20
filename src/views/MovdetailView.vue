<template>
  <div class="text-white w-11/12 m-auto mt-36">
    <!-- Movie basic info -->
    <div class="flex relative my-movinfo">
      <img :src="detailList.image" alt class="rounded-2xl my-imgheight" />
      <div class="ml-20">
        <h1 class="text-8xl font-semibold">{{detailList.fullTitle}}</h1>
        <!-- the role of stars -->
        <div class="text-4xl mt-6 flex items-center">
          <span class="mr-3">
            <svg
              t="1678689919724"
              class="icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="2362"
              width="25"
              height="25"
            >
              <path
                d="M313.991837 914.285714c-20.37551 0-40.228571-6.269388-56.946939-18.808163-30.302041-21.942857-44.930612-58.514286-38.661225-95.085714l24.032654-141.061225c3.134694-18.285714-3.134694-36.571429-16.195919-49.110204L123.297959 509.910204c-26.644898-26.122449-36.04898-64.261224-24.555102-99.787755 11.493878-35.526531 41.795918-61.126531 78.889796-66.35102l141.583674-20.375511c18.285714-2.612245 33.959184-14.106122 41.795918-30.30204l63.216326-128.522449C440.946939 130.612245 474.383673 109.714286 512 109.714286s71.053061 20.897959 87.24898 54.334694L662.987755 292.571429c8.359184 16.195918 24.032653 27.689796 41.795918 30.30204l141.583674 20.375511c37.093878 5.22449 67.395918 30.82449 78.889796 66.35102 11.493878 35.526531 2.089796 73.665306-24.555102 99.787755l-102.4 99.787755c-13.061224 12.538776-19.330612 31.346939-16.195919 49.110204l24.032654 141.061225c6.269388 37.093878-8.359184 73.142857-38.661225 95.085714-30.302041 21.942857-69.485714 24.555102-102.4 7.314286L538.122449 836.440816c-16.195918-8.359184-35.526531-8.359184-51.722449 0l-126.955102 66.87347c-14.628571 7.314286-30.302041 10.971429-45.453061 10.971428z m162.481632-96.653061z"
                fill="#e3ac63"
                p-id="2363"
              />
            </svg>
          </span>
          <span>{{detailList.imDbRating}}</span>
          <span class="mx-5 text-gray-400">|</span>
          <span>{{detailList.genres}}</span>
          <span class="mx-5 text-gray-400">|</span>
          <span>{{detailList.releaseDate}}</span>
          <span class="mx-5 text-gray-400">|</span>
          <span>{{detailList.runtimeStr}}</span>
        </div>
        <!-- the role of countries and languages -->
        <div class="text-4xl mt-6 flex items-center">
          <span class="mr-3">
            <span class="text-gray-500">Countries:</span>
            {{detailList.countries}}
          </span>
          <span class="mx-5 text-gray-400">|</span>
          <span>
            <span class="text-gray-500">Language:</span>
            {{detailList.languages}}
          </span>
        </div>
        <!-- The director -->
        <div class="text-4xl mt-20 flex">
          <span class="text-gray-500 mr-3">Directors:</span>
          <ul class="my-director-ul">
            <li
              class="my-director"
              v-for="(director, index) in detailList.directorList"
              :key="index"
            >
              <span @click="toDirector(director.id)">{{director.name}}</span>
            </li>
          </ul>
        </div>
        <!-- The awards -->
        <!-- <div class="text-4xl mt-6 flex">
          <span class="text-gray-500 mr-3">Awards:</span>
          {{detailList.awards}}
        </div>-->
        <!-- The storyline -->
        <div class="text-4xl mt-6 flex">
          <span class="text-gray-500 mr-3">Storyline:</span>
          <span>{{detailList.plot}}</span>
        </div>
        <!-- Buttons -->
        <div class="mt-20 ml-40 absolute my-infobuttons">
          <!-- add to wishlist button -->
          <button class="my-button-wishlist" @click="addWishlist">
            <!-- 未加入收藏夹的svg -->
            <svg
              v-if="toggleWish"
              t="1678708914663"
              class="inline icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="9706"
              id="mx_n_1678708914664"
              width="30"
              height="30"
            >
              <path
                d="M811.44 913.81a27.5 27.5 0 0 1-12.63-3.07L512 762.44l-286.81 148.3a27.496 27.496 0 0 1-26.93-0.94 27.49 27.49 0 0 1-13.2-23.49V175.12c0-35.8 29.13-64.93 64.93-64.93h524.03c35.8 0 64.93 29.13 64.93 64.93V886.3c0 9.6-5 18.5-13.2 23.49a27.512 27.512 0 0 1-14.31 4.02zM512 703.98c4.33 0 8.67 1.02 12.63 3.07l259.31 134.08V175.12c0-5.48-4.46-9.93-9.93-9.93H249.99c-5.48 0-9.93 4.46-9.93 9.93v666.01l259.31-134.08a27.47 27.47 0 0 1 12.63-3.07z"
                fill="#ffffff"
                p-id="9707"
              />
              <path
                d="M512 575.99c-15.19 0-27.5-12.31-27.5-27.5V323.91c0-15.19 12.31-27.5 27.5-27.5s27.5 12.31 27.5 27.5v224.58c0 15.19-12.31 27.5-27.5 27.5z"
                fill="#ffffff"
                p-id="9708"
              />
              <path
                d="M636.22 463.7H387.78c-15.19 0-27.5-12.31-27.5-27.5s12.31-27.5 27.5-27.5h248.44c15.19 0 27.5 12.31 27.5 27.5s-12.31 27.5-27.5 27.5z"
                fill="#ffffff"
                p-id="9709"
              />
            </svg>
            <!-- 加入收藏夹的svg -->
            <svg
              v-else
              t="1681047346226"
              class="inline icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="2393"
              width="32"
              height="32"
            >
              <path
                d="M964.693333 229.333333a55.466667 55.466667 0 0 1 0 78.08L472.106667 794.666667a56.533333 56.533333 0 0 1-33.92 16h-7.466667a55.253333 55.253333 0 0 1-37.546667-16.213334L59.093333 464.853333a55.253333 55.253333 0 0 1 0-77.866666 55.893333 55.893333 0 0 1 78.933334 0l294.4 289.706666 453.333333-448a56.32 56.32 0 0 1 78.933333 0.64z"
                fill="#e6e6e6"
                p-id="2394"
              />
            </svg>
            Wish List
          </button>
          <!-- play trailder -->
          <button class="ml-20 my-button-wishlist" @click="getTrailer">
            <svg
              t="1680486809082"
              class="inline icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="7666"
              width="29"
              height="29"
            >
              <path
                d="M423.687947 757.47897a100.195631 100.195631 0 0 1-100.195631-101.197587V366.716009a100.195631 100.195631 0 0 1 153.299316-85.166286l232.453863 145.283665a100.195631 100.195631 0 0 1 0 170.332573L476.791632 741.447669a100.195631 100.195631 0 0 1-52.101729 15.029345z m0-410.802087a21.041083 21.041083 0 0 0-10.019563 3.005869 20.039126 20.039126 0 0 0-10.019563 17.033257v289.565374a20.039126 20.039126 0 0 0 31.060646 17.033257l232.453863-145.283665a20.039126 20.039126 0 0 0 0-34.066514L433.70751 349.682752a19.03717 19.03717 0 0 0-10.019563-4.007825z"
                fill="#e6e6e6"
                p-id="7667"
              />
              <path
                d="M512.862059 1023.999349A511.999674 511.999674 0 0 1 313.472753 40.078252a511.999674 511.999674 0 0 1 398.778611 942.840888 508.993805 508.993805 0 0 1-199.389305 41.080209z m0-943.842844C274.396457 80.156505 81.018889 273.534073 81.018889 511.999674s193.377568 431.84317 431.84317 431.84317 431.84317-194.379524 431.843169-431.84317S750.325704 80.156505 512.862059 80.156505z"
                fill="#e6e6e6"
                p-id="7668"
              />
            </svg>
            Play Trailer
          </button>
          <!-- share button -->
          <button
            class="float-right mr-10 mt-3 absolute my-button-share"
            v-popover="popoverRef"
            v-click-outside="onClickOutside"
          >
            <svg
              t="1678709578048"
              class="icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="2544"
              width="32"
              height="32"
            >
              <path
                d="M819.226977 659.43304C757.33302 659.43304 704.164682 694.409159 676.681057 745.296498L315.975759 562.422359C324.981478 542.214729 330.219749 519.971606 330.219749 496.421706 330.219749 471.397634 324.105457 447.973836 314.007223 426.795329L690.652752 271.575558C720.409572 309.839265 766.36664 334.891235 818.592 334.891235 908.4115 334.891235 981.226149 262.07882 981.226149 172.257089 981.226149 82.43759 908.410385 9.622944 818.592 9.622944 728.77027 9.622944 655.957857 82.43759 655.957857 172.257089 655.957857 180.697023 657.201027 188.804401 658.441961 196.897274L258.632648 361.660652C232.649975 344.073273 201.323016 333.787559 167.585604 333.787559 77.763872 333.787559 4.951458 406.603321 4.951458 496.421705 4.951458 586.243436 77.763874 659.055849 167.585604 659.055849 203.650889 659.055849 236.656237 646.933282 263.626526 627.0649L657.042563 826.520946C659.457479 914.230181 730.931866 984.701332 819.228092 984.701332 909.047592 984.701332 981.862241 911.888919 981.862241 822.067189 981.861126 732.248804 909.046477 659.43304 819.226977 659.43304L819.226977 659.43304Z"
                fill="#ffffff"
                p-id="2545"
              />
            </svg>
          </button>
        </div>
      </div>
      <!-- 预告片弹窗开始 -->
      <v-dialog v-model="showDialog" @v-click-outside="closeTrailer">
        <iframe
          class="youtube"
          v-if="trailerState.trailerUrl"
          :src="trailerState.trailerUrl"
          width="560"
          height="315"
          frameborder="0"
        ></iframe>
      </v-dialog>
      <!-- 预告片弹窗结束 -->
      <!-- 分享弹窗开始 -->
      <el-popover ref="popoverRef" trigger="click" title="Share" virtual-triggering persistent>
        <div class="share-svg">
          <svg
            t="1681730506827"
            class="icon"
            viewBox="0 0 1024 1024"
            version="1.1"
            xmlns="http://www.w3.org/2000/svg"
            p-id="2734"
            id="mx_n_1681730506828"
            width="32"
            height="32"
            @click="toTwitter"
          >
            <path
              d="M1024 512c0-282.763636-229.236364-512-512-512C229.236364 0 0 229.236364 0 512s229.236364 512 512 512C794.763636 1024 1024 794.763636 1024 512zM236.311273 693.946182c8.843636 1.117091 17.873455 1.722182 26.996364 1.722182 53.015273 0.093091 101.794909-19.037091 140.474182-51.153455-49.524364-1.163636-91.275636-36.165818-105.658182-84.200727 6.888727 1.442909 14.010182 2.280727 21.271273 2.327273 10.333091 0.046545 20.293818-1.349818 29.789091-4.049455-51.758545-11.450182-90.763636-60.555636-90.763636-119.063273 0-0.512 0-1.024 0-1.536 15.266909 9.216 32.674909 14.801455 51.246545 15.639273C279.365818 431.709091 259.397818 394.472727 259.397818 352.581818c0-22.155636 5.585455-42.821818 15.313455-60.509091 55.808 73.774545 139.170909 122.740364 233.146182 128.837818-1.954909-8.797091-2.932364-17.966545-2.932364-27.322182 0-66.141091 50.641455-118.923636 113.105455-117.899636 32.535273 0.558545 61.952 15.499636 82.571636 38.958545 25.786182-4.933818 49.989818-14.429091 71.819636-27.694545-8.424727 27.601455-26.391273 50.594909-49.757091 64.977455 22.900364-2.56 44.683636-8.610909 64.977455-17.780364-15.173818 23.598545-34.350545 44.218182-56.459636 60.695273 0.232727 5.12 0.325818 10.24 0.325818 15.36 0 157.044364-113.803636 338.152727-321.861818 338.059636C345.832727 748.311273 286.347636 728.296727 236.311273 693.946182z"
              p-id="2735"
            />
          </svg>
          <svg
            t="1681730535261"
            class="icon"
            viewBox="0 0 1024 1024"
            version="1.1"
            xmlns="http://www.w3.org/2000/svg"
            p-id="3640"
            width="32"
            height="32"
            @click="toFacebook"
          >
            <path
              d="M1024 512c0-282.763636-229.236364-512-512-512C229.236364 0 0 229.236364 0 512s229.236364 512 512 512C794.763636 1024 1024 794.763636 1024 512zM374.504727 512 374.504727 414.021818l60.043636 0L434.548364 354.769455c0-79.918545 23.877818-137.495273 111.383273-137.495273l104.075636 0 0 97.745455-73.262545 0c-36.724364 0-45.056 24.389818-45.056 49.943273l0 49.058909 112.919273 0L629.201455 512l-97.512727 0 0 295.517091L434.548364 807.517091 434.548364 512 374.504727 512z"
              p-id="3641"
            />
          </svg>
          <svg
            t="1681740594756"
            class="icon"
            viewBox="0 0 1024 1024"
            version="1.1"
            xmlns="http://www.w3.org/2000/svg"
            p-id="4319"
            width="32"
            height="32"
            @click="toTelegram"
          >
            <path
              d="M512 16C238 16 16 238 16 512s222 496 496 496 496-222 496-496S786 16 512 16z m243.6 339.8l-81.4 383.6c-6 27.2-22.2 33.8-44.8 21l-124-91.4-59.8 57.6c-6.6 6.6-12.2 12.2-25 12.2l8.8-126.2 229.8-207.6c10-8.8-2.2-13.8-15.4-5l-284 178.8-122.4-38.2c-26.6-8.4-27.2-26.6 5.6-39.4l478.2-184.4c22.2-8 41.6 5.4 34.4 39z"
              p-id="4320"
            />
          </svg>
        </div>
      </el-popover>
      <!-- 分享弹窗结束 -->
    </div>
    <hr class="my-20" />
    <!-- Cast part start注释开始 连接API放开-->
    <div class="movieCast">
      <h1 class="text-white text-7xl font-semibold mb-12">Cast</h1>
      <el-scrollbar class="my-castpart">
        <ul class="scrollbar-flex-content flex items-start">
          <li
            v-for="(actor,index) in detailList.actorList"
            :key="index"
            v-show="index<10"
            class="scrollbar-demo-item flex-col"
          >
            <img
              :src="actor.image"
              class="my-cast-img hover:opacity-75 transition ease-in-out"
              @click="toDirector(actor.id)"
            />
            <span class="text-white text-4xl mt-5">{{actor.name}}</span>
            <span class="text-white text-4xl mt-2">({{actor.asCharacter}})</span>
          </li>
        </ul>
      </el-scrollbar>
    </div>
    <!-- Cast part end注释结束-->
    <!-- Similar part start注释开始 连接API放开-->
    <div class="movSimilar">
      <h1 class="text-white text-7xl font-semibold mb-12 mt-20">Related</h1>
      <el-scrollbar class="my-similarpart">
        <ul class="scrollbar-flex-content">
          <li
            v-for="(similar,index) in detailList.similars"
            :key="index"
            class="scrollbar-demo-item2 flex-col"
          >
            <img
              :src="similar.image"
              class="hover:opacity-75 transition ease-in-out"
              @click="toDetail(similar.id)"
              alt
            />
            <div class="my-similar-div mt-5">
              <span class="text-white text-4xl mx-3 float-left my-similar-title">{{similar.title}}</span>
              <span class="text-3xl mx-3 mr-5 float-right text-yellow-400">{{similar.imDbRating}}</span>
            </div>
          </li>
        </ul>
      </el-scrollbar>
    </div>
    <!-- Similar part end注释结束-->

    <!-- review part start 注释开始 -->
    <div class="my-commentPart">
      <h1 class="text-white text-7xl font-semibold mb-12 mt-20">Review</h1>
      <!-- star rating -->
      <div class="demo-rate-block">
        <el-rate v-model="value" size="small" clearable :colors="colors" allow-half />
        <span class="rateText">{{value*2}}</span>
      </div>
      <!-- comment textarea -->
      <form @submit.prevent="addComment">
        <el-input
          v-model="state.commentText"
          maxlength="500"
          placeholder="Please input"
          show-word-limit
          type="textarea"
          clearable
        />
        <button class="my-button-submit">Submit</button>
      </form>

      <!-- comment list -->
      <ul class="mt-36">
        <transition-group name="list" tag="ul">
          <li class="my-comList" v-for="(comment, index) in state.comments" :key="index">
            <img class="avator" :src="comment.image_url" alt />
            <div class="com_usertext">
              <small v-if="state.user_id==comment.user_id">{{ comment.user_name }}</small>
              <small
                v-if="state.user_id!=comment.user_id"
                class="my-comment-name"
                @click="toOtherWishList(comment.id)"
              >{{ comment.user_name }}</small>
              <span>{{comment.imDbRating}}</span>
              <p class="my-comment-text">{{ comment.comment }}</p>
            </div>
            <div
              class="deletdiv"
              v-if="state.user_id==comment.user_id"
              @click="deleteCom(index)"
            >Delete</div>
            <div
              class="bandiv"
              v-if="state.user_id!=comment.user_id"
              @click="banCom(index, comment.user_id)"
            >Ban</div>
          </li>
        </transition-group>
      </ul>
    </div>
    <!-- review part end 注释结束-->
  </div>
</template>



<script>
import {
  ref,
  unref,
  onMounted,
  reactive,
  inject,
  watch,
  onBeforeUnmount,
} from 'vue'
import axios from 'axios'
import { ElNotification } from 'element-plus'
import { useStore } from 'vuex'
import { useRouter } from 'vue-router'
import { ClickOutside as vClickOutside } from 'element-plus'

export default {
  name: 'MovdetailView',
  components: {},
  setup() {
    const detailList1 = ref({
      id: 'tt1375666',
      title: 'Inception',
      originalTitle: '',
      fullTitle: 'Inception (2010)',
      type: 'Movie',
      year: '2010',
      image:
        'https://m.media-amazon.com/images/M/MV5BMjAxMzY3NjcxNF5BMl5BanBnXkFtZTcwNTI5OTM0Mw@@._V1_Ratio0.6762_AL_.jpg',
      releaseDate: '2010-07-16',
      runtimeMins: '148',
      runtimeStr: '2h 28min',
      plot: 'A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O., but his tragic past may doom the project and his team to disaster.',
      plotLocal: '',
      plotLocalIsRtl: false,
      awards:
        'Top rated movie #14 | Won 4 Oscars, 158 wins & 220 nominations total',
      directors: 'Christopher Nolan',
      directorList: [
        {
          id: 'nm0634240',
          name: 'Christopher Nolan',
        },
      ],
      writers: 'Christopher Nolan',
      writerList: [
        {
          id: 'nm0634240',
          name: 'Christopher Nolan',
        },
      ],
      stars: 'Leonardo DiCaprio, Joseph Gordon-Levitt, Elliot Page',
      starList: [
        {
          id: 'nm0000138',
          name: 'Leonardo DiCaprio',
        },
        {
          id: 'nm0330687',
          name: 'Joseph Gordon-Levitt',
        },
        {
          id: 'nm0680983',
          name: 'Elliot Page',
        },
      ],
      actorList: [
        {
          id: 'nm0000138',
          image:
            'https://m.media-amazon.com/images/M/MV5BMjI0MTg3MzI0M15BMl5BanBnXkFtZTcwMzQyODU2Mw@@._V1_Ratio1.0000_AL_.jpg',
          name: 'Leonardo DiCaprio',
          asCharacter: 'Cobb',
        },
        {
          id: 'nm0330687',
          image:
            'https://m.media-amazon.com/images/M/MV5BMTY3NTk0NDI3Ml5BMl5BanBnXkFtZTgwNDA3NjY0MjE@._V1_Ratio1.0000_AL_.jpg',
          name: 'Joseph Gordon-Levitt',
          asCharacter: 'Arthur',
        },
        {
          id: 'nm0680983',
          image:
            'https://m.media-amazon.com/images/M/MV5BNmNhZmFjM2ItNTlkNi00ZTQ4LTk3NzYtYTgwNTJiMTg4OWQzXkEyXkFqcGdeQXVyMTM1MjAxMDc3._V1_Ratio1.0000_AL_.jpg',
          name: 'Elliot Page',
          asCharacter: 'Ariadne',
        },
        {
          id: 'nm0913822',
          image:
            'https://m.media-amazon.com/images/M/MV5BMTQzMTUzNjc4Nl5BMl5BanBnXkFtZTcwMTUyODU2Mw@@._V1_Ratio1.0000_AL_.jpg',
          name: 'Ken Watanabe',
          asCharacter: 'Saito',
        },
        {
          id: 'nm0362766',
          image:
            'https://m.media-amazon.com/images/M/MV5BMTQ3ODEyNjA4Nl5BMl5BanBnXkFtZTgwMTE4ODMyMjE@._V1_Ratio1.0000_AL_.jpg',
          name: 'Tom Hardy',
          asCharacter: 'Eames',
        },
        {
          id: 'nm2438307',
          image:
            'https://m.media-amazon.com/images/M/MV5BMTI5Nzc2NTc2MF5BMl5BanBnXkFtZTcwMDM2MTc1Mg@@._V1_Ratio1.5000_AL_.jpg',
          name: 'Dileep Rao',
          asCharacter: 'Yusuf',
        },
        {
          id: 'nm0614165',
          image:
            'https://m.media-amazon.com/images/M/MV5BMTUzMjg1NzIyOV5BMl5BanBnXkFtZTYwMzg2Mjgy._V1_Ratio1.0000_AL_.jpg',
          name: 'Cillian Murphy',
          asCharacter: 'Robert Fischer',
        },
        {
          id: 'nm0000297',
          image:
            'https://m.media-amazon.com/images/M/MV5BMTk1OTQ5MzUzM15BMl5BanBnXkFtZTgwMDUxMTY1NDE@._V1_Ratio1.0000_AL_.jpg',
          name: 'Tom Berenger',
          asCharacter: 'Browning',
        },
        {
          id: 'nm0182839',
          image:
            'https://m.media-amazon.com/images/M/MV5BMTQxNTEzNTkwNF5BMl5BanBnXkFtZTcwNzQ2NDIwOQ@@._V1_Ratio1.0000_AL_.jpg',
          name: 'Marion Cotillard',
          asCharacter: 'Mal',
        },
        {
          id: 'nm0000592',
          image:
            'https://m.media-amazon.com/images/M/MV5BMTMyMjIxMTQ2NV5BMl5BanBnXkFtZTYwNDQ0NTE1._V1_Ratio1.0000_AL_.jpg',
          name: 'Pete Postlethwaite',
          asCharacter: 'Maurice Fischer',
        },
        {
          id: 'nm0000323',
          image:
            'https://m.media-amazon.com/images/M/MV5BMjAwNzIwNTQ4Ml5BMl5BanBnXkFtZTYwMzE1MTUz._V1_Ratio1.0000_AL_.jpg',
          name: 'Michael Caine',
          asCharacter: 'Miles',
        },
        {
          id: 'nm0001305',
          image:
            'https://m.media-amazon.com/images/M/MV5BMTQ3MjU1MDMxM15BMl5BanBnXkFtZTgwODk5ODE4MDE@._V1_Ratio1.0000_AL_.jpg',
          name: 'Lukas Haas',
          asCharacter: 'Nash',
        },
        {
          id: 'nm2581730',
          image: 'https://imdb-api.com/images/original/nopicture.jpg',
          name: 'Tai-Li Lee',
          asCharacter: 'Tadashi',
        },
        {
          id: 'nm3637500',
          image:
            'https://m.media-amazon.com/images/M/MV5BNGY5NWFkMTItNGFkNi00NzNiLWEyMDctZmM0NWNjMmVkNjg2XkEyXkFqcGdeQXVyMTAwMzUyMzUy._V1_Ratio1.0000_AL_.jpg',
          name: 'Claire Geare',
          asCharacter: 'Phillipa (3 Years Old)',
        },
        {
          id: 'nm3960408',
          image:
            'https://m.media-amazon.com/images/M/MV5BN2ZjZTA4MGUtNGFiOS00MmExLTljMTQtNmVlODJmYTU2ZDU4L2ltYWdlL2ltYWdlXkEyXkFqcGdeQXVyNDAxOTExNTM@._V1_Ratio2.4000_AL_.jpg',
          name: 'Magnus Nolan',
          asCharacter: 'James (20 Months Old)',
        },
        {
          id: 'nm2855622',
          image:
            'https://m.media-amazon.com/images/M/MV5BZDI5MDRjZjEtMjJmNi00Zjc0LWE1ODMtNjBlYjg3ODU3MzY0XkEyXkFqcGdeQXVyMTI0NjI2Mzg5._V1_Ratio1.0000_AL_.jpg',
          name: 'Taylor Geare',
          asCharacter: 'Phillipa (5 Years Old)',
        },
        {
          id: 'nm3638213',
          image: 'https://imdb-api.com/images/original/nopicture.jpg',
          name: 'Johnathan Geare',
          asCharacter: 'James (3 Years Old)',
        },
        {
          id: 'nm0556070',
          image:
            'https://m.media-amazon.com/images/M/MV5BNmVlMWVhYzktODE1Ny00YWYzLTlhOGYtNTZlZmNkMTJiMDAyXkEyXkFqcGdeQXVyNDAxMDUxOA@@._V1_Ratio1.0000_AL_.jpg',
          name: 'Tohoru Masamune',
          asCharacter: 'Japanese Security Guard',
        },
      ],
      fullCast: null,
      genres: 'Action, Adventure, Sci-Fi',
      genreList: [
        {
          key: 'Action',
          value: 'Action',
        },
        {
          key: 'Adventure',
          value: 'Adventure',
        },
        {
          key: 'Sci-Fi',
          value: 'Sci-Fi',
        },
      ],
      companies: 'Warner Bros., Legendary Entertainment, Syncopy',
      companyList: [
        {
          id: 'co0002663',
          name: 'Warner Bros.',
        },
        {
          id: 'co0159111',
          name: 'Legendary Entertainment',
        },
        {
          id: 'co0147954',
          name: 'Syncopy',
        },
      ],
      countries: 'USA, UK',
      countryList: [
        {
          key: 'USA',
          value: 'USA',
        },
        {
          key: 'UK',
          value: 'UK',
        },
      ],
      languages: 'English, Japanese, French',
      languageList: [
        {
          key: 'English',
          value: 'English',
        },
        {
          key: 'Japanese',
          value: 'Japanese',
        },
        {
          key: 'French',
          value: 'French',
        },
      ],
      contentRating: 'PG-13',
      imDbRating: '8.8',
      imDbRatingVotes: '2379814',
      metacriticRating: '74',
      ratings: null,
      wikipedia: null,
      posters: null,
      images: null,
      trailer: null,
      boxOffice: {
        budget: '$160,000,000 (estimated)',
        openingWeekendUSA: '$62,785,337',
        grossUSA: '$292,587,330',
        cumulativeWorldwideGross: '$836,504,484',
      },
      tagline: null,
      keywords:
        'dream,ambiguous ending,subconscious,mindbender,surprise ending',
      keywordList: [
        'dream',
        'ambiguous ending',
        'subconscious',
        'mindbender',
        'surprise ending',
      ],
      similars: [
        {
          id: 'tt0816692',
          title: 'Interstellar',
          image:
            'https://m.media-amazon.com/images/M/MV5BZjdkOTU3MDktN2IxOS00OGEyLWFmMjktY2FiMmZkNWIyODZiXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_Ratio0.6763_AL_.jpg',
          imDbRating: '8.6',
        },
        {
          id: 'tt0137523',
          title: 'Fight Club',
          image:
            'https://m.media-amazon.com/images/M/MV5BNDIzNDU0YzEtYzE5Ni00ZjlkLTk5ZjgtNjM3NWE4YzA3Nzk3XkEyXkFqcGdeQXVyMjUzOTY1NTc@._V1_Ratio0.6763_AL_.jpg',
          imDbRating: '8.8',
        },
        {
          id: 'tt0468569',
          title: 'The Dark Knight',
          image:
            'https://m.media-amazon.com/images/M/MV5BMTMxNTMwODM0NF5BMl5BanBnXkFtZTcwODAyMTk2Mw@@._V1_Ratio0.6763_AL_.jpg',
          imDbRating: '9.0',
        },
        {
          id: 'tt0109830',
          title: 'Forrest Gump',
          image:
            'https://m.media-amazon.com/images/M/MV5BNWIwODRlZTUtY2U3ZS00Yzg1LWJhNzYtMmZiYmEyNmU1NjMzXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_Ratio0.6957_AL_.jpg',
          imDbRating: '8.8',
        },
        {
          id: 'tt7286456',
          title: 'Joker',
          image:
            'https://m.media-amazon.com/images/M/MV5BNGVjNWI4ZGUtNzE0MS00YTJmLWE0ZDctN2ZiYTk2YmI3NTYyXkEyXkFqcGdeQXVyMTkxNjUyNQ@@._V1_Ratio0.6763_AL_.jpg',
          imDbRating: '8.4',
        },
        {
          id: 'tt0111161',
          title: 'The Shawshank Redemption',
          image:
            'https://m.media-amazon.com/images/M/MV5BNDE3ODcxYzMtY2YzZC00NmNlLWJiNDMtZDViZWM2MzIxZDYwXkEyXkFqcGdeQXVyNjAwNDUxODI@._V1_Ratio0.6763_AL_.jpg',
          imDbRating: '9.3',
        },
        {
          id: 'tt0133093',
          title: 'The Matrix',
          image:
            'https://m.media-amazon.com/images/M/MV5BNzQzOTk3OTAtNDQ0Zi00ZTVkLWI0MTEtMDllZjNkYzNjNTc4L2ltYWdlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_Ratio0.6763_AL_.jpg',
          imDbRating: '8.7',
        },
        {
          id: 'tt0110912',
          title: 'Pulp Fiction',
          image:
            'https://m.media-amazon.com/images/M/MV5BNGNhMDIzZTUtNTBlZi00MTRlLWFjM2ItYzViMjE3YzI5MjljXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_Ratio0.6860_AL_.jpg',
          imDbRating: '8.9',
        },
        {
          id: 'tt0114369',
          title: 'Se7en',
          image:
            'https://m.media-amazon.com/images/M/MV5BOTUwODM5MTctZjczMi00OTk4LTg3NWUtNmVhMTAzNTNjYjcyXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_Ratio0.6763_AL_.jpg',
          imDbRating: '8.6',
        },
        {
          id: 'tt0993846',
          title: 'The Wolf of Wall Street',
          image:
            'https://m.media-amazon.com/images/M/MV5BMjIxMjgxNTk0MF5BMl5BanBnXkFtZTgwNjIyOTg2MDE@._V1_Ratio0.6763_AL_.jpg',
          imDbRating: '8.2',
        },
        {
          id: 'tt1130884',
          title: 'Shutter Island',
          image:
            'https://m.media-amazon.com/images/M/MV5BYzhiNDkyNzktNTZmYS00ZTBkLTk2MDAtM2U0YjU1MzgxZjgzXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_Ratio0.6763_AL_.jpg',
          imDbRating: '8.2',
        },
        {
          id: 'tt1853728',
          title: 'Django Unchained',
          image:
            'https://m.media-amazon.com/images/M/MV5BMjIyNTQ5NjQ1OV5BMl5BanBnXkFtZTcwODg1MDU4OA@@._V1_Ratio0.6763_AL_.jpg',
          imDbRating: '8.4',
        },
      ],
      tvSeriesInfo: null,
      tvEpisodeInfo: null,
      errorMessage: '',
    })

    const directorList = ref([
      { id: 'nm0634240', name: 'Christopher Nolan' },
      { id: 'nm0634241', name: 'Christopher Nolan1' },
      { id: 'nm0634242', name: 'Christopher Nolan2' },
      // { id: 'nm0634243', name: 'Christopher Nolan3' },
    ])

    let user = JSON.parse(localStorage.getItem('user'))

    const movieId = ref('')

    // 更换wish list的svg
    const toggleWish = ref()

    const router = useRouter()
    // 跳转到编剧页面
    function toDirector(id) {
      console.log('This is director id:', id)
      router.push({
        name: 'director',
        params: { id: id },
      })
    }

    // rating part start
    //这个value是rating的value
    const value = ref(null)
    const colors = ref(['#99A9BF', '#F7BA2A', '#FF9900']) // same as { 2: '#99A9BF', 4: { value: '#F7BA2A', excluded: true }, 5: '#FF9900' }
    // rating part end

    //评论区部分
    const state = reactive({
      comments: [],
      commentText: '',
      avator: '',
      user_id: '',
      user_name: '',
    })

    // 这是添加评论的事件
    function addComment() {
      let newV = value.value * 2

      if (state.user_id == '') {
        ElNotification({
          title: 'Warning',
          message: 'You have to log in first!',
          type: 'warning',
        })
      } else {
        if (newV == 0 || state.commentText == '') {
          console.log('未输入任何信息，不允许提交！')
          ElNotification({
            title: 'Warning',
            message: 'You have to both rate and comment!',
            type: 'warning',
          })
        } else {
          console.log('不为空')
          let newComment = {
            comment: state.commentText,
            user_name: state.user_name,
            image_url: state.avator,
            imDbRating: newV,
            user_id: state.user_id,
          }
          state.comments.unshift(newComment)

          try {
            // 发送上传请求
            axios
              .post('/moapi/comment/add_comment', {
                // 在这里传递需要提交的数据
                comment: state.commentText,
                movie_id: movieId.value,
                user_id: state.user_id,
                imDbRating: newV,
              })
              .then((res) => {
                console.log('这是res:', res.data)
                ElNotification({
                  title: 'Success!',
                  message: 'Comment success!',
                  type: 'success',
                })
              })
          } catch (error) {
            console.error(error)
          }
          state.commentText = ''
          value.value = 0
        }
      }
    }

    // 链接API就把下面的打开的开始部分
    // 🌟🌟🌟🌟🌟🌟🌟🌟🌟👇
    const detailList = ref({
      image: '',
      fullTitle: '',
      countries: '',
      languages: '',

      plot: '',
      imDbRating: '',
      genres: '',
      releaseDate: '',
      runtimeStr: '',
      actorList: [],
      directorList: [],
      similars: [],
    })



    const videoUrl = ref('')
    const text = ref('')
    const trailerState = reactive({
      trailerUrl: null,
      imdbId: null,
    })
    const showDialog = ref(false)

    // 跳转到对应的movdetail页面
    function toDetail(id) {
      console.log('loggggg', id)

      router.push({
        name: 'movdetail',
        params: { id: id },
      })
    }

    // 关闭预告片事件
    function closeTrailer() {
      showDialog.value = false
      showShare.value = false
      console.log(showDialog)
    }
    // 🌟🌟🌟🌟🌟🌟🌟🌟🌟👆

    onMounted(() => {
      const store = useStore()
      const $router = useRouter()
      movieId.value = $router.currentRoute.value.params.id
      state.user_id = user ? user.id : ''
      state.user_name = user ? user.user_name : ''
      state.avator = user ? user.image_url : ''
      console.log('$router:', movieId.value)
      console.log('这是user:', user)
      // 🌟🌟🌟🌟🌟🌟🌟🌟🌟👇
      axios
        .get('https://imdb-api.com/en/API/Title/k_4zq1ilzi/' + movieId.value)
        .then((result) => {
          detailList.value.fullTitle = result.data.fullTitle
          detailList.value.countries = result.data.countries
          detailList.value.languages = result.data.languages
          detailList.value.plot = result.data.plot
          detailList.value.image = result.data.image
          detailList.value.imDbRating = result.data.imDbRating
          detailList.value.genres = result.data.genres
          detailList.value.releaseDate = result.data.releaseDate
          detailList.value.runtimeStr = result.data.runtimeStr
          detailList.value.awards = result.data.awards


          result.data.actorList.forEach((element) => {
            detailList.value.actorList.push(element)
          })
          result.data.similars.forEach((element) => {
            detailList.value.similars.push(element)
          })

          result.data.directorList.forEach((element) => {
            detailList.value.directorList.push(element)
          })


          // 关于传history的axios
          let isLogin = store.getters['getLogin']
          console.log('islogin', isLogin)
          if (isLogin) {
            let moviedetail = result.data
            moviedetail.user_id = user.id
            moviedetail.movie_id = moviedetail.id
            console.log('detail', moviedetail)
            axios
              .post('/moapi/user_edit/add_history', moviedetail)
              .then((res) => {
                console.log('这里是传history的result', res)
              })
          }
        })
      // 🌟🌟🌟🌟🌟🌟🌟🌟🌟👆

      // 关于评论的axios
      axios
        .get(
          '/moapi/comment/show_comment' +
            `?user_id=` +
            state.user_id +
            `&movie_id=` +
            movieId.value
        )
        .then((result) => {
          if (result.data.comments.length > 0) {
            result.data.comments.forEach((item) => {
              state.comments.unshift(item)
            })
            console.log('这是展示评论的result:', result)
            console.log('这是state.comments:', state.comments)
          }
        })

      // 关于展示此电影是否被收藏的状态
      axios
        .get(
          '/moapi/user_edit/like_or_not' +
            `?user_id=` +
            state.user_id +
            `&movie_id=` +
            movieId.value
        )
        .then((result) => {
          console.log('此电影是否被收藏？', result.data.message)
          if (result.data.message == 'success') {
            console.log('此电影已被收藏')
            toggleWish.value = false
            console.log('towish', toggleWish)
          } else {
            console.log('此电影未被收藏')
            toggleWish.value = true
          }
        })

      // 关闭弹窗1
      document.addEventListener('click', bodyCloseMenus)
    })

    // // 关闭弹窗2
    const bodyCloseMenus = () => {
      if (trailerState.trailerUrl != null) {
        trailerState.trailerUrl = null
      }
    }

    // 关闭弹窗3
    onBeforeUnmount(() => {
      document.removeEventListener('click', bodyCloseMenus)
    })

    // 获取预告片的api
    const getTrailer = async () => {
      trailerState.imdbId = movieId.value
      console.log('getTrailer', trailerState.imdbId)
      try {
        const response = await axios.get(
          `https://imdb-api.com/en/API/YouTubeTrailer/k_4zq1ilzi/${trailerState.imdbId}`
        )
        if (response.data.videoUrl) {
          let urlList = response.data.videoUrl.split('watch?v=')
          let pre_url = urlList[0]
          let key = urlList[1]
          // console.log('获取预告片pre_url',pre_url);
          // console.log(key);
          let new_url = pre_url + 'embed/' + key
          console.log(new_url)
          trailerState.trailerUrl = new_url
          showDialog.value = true
        }
      } catch (error) {
        console.error('ero', error)
      }
    }

    // 关于分享电影的事件
    const buttonRef = ref()
    const popoverRef = ref()
    const onClickOutside = () => {
      unref(popoverRef).popperRef?.delayHide?.()
    }
    function toTwitter() {
      let text = 'I found a great movie in MarSee! Come to see more!'
      let twitterURL = ''
      twitterURL =
        'https://twitter.com/intent/tweet?text=' +
        text +
        '&url=' +
        window.location.href
      console.log('url', twitterURL)
      window.open(twitterURL)
    }
    function toFacebook() {
      let text = 'MarSee!'

      let faceBookURL = 'https://www.facebook.com/sharer.php?t='
      let local = window.location.href
      faceBookURL = faceBookURL + text + '&u=' + local
      console.log('url', faceBookURL)
      window.open(faceBookURL)
    }
    function toTelegram() {
      let text = 'I found a great movie in MarSee! Come to see more!'
      let faceBookURL = ''
      faceBookURL =
        'https://t.me/share/url?url=' +
        window.location.href +
        '&text=' +
        text +
        '&to='
      console.log('url', faceBookURL)
      window.open(faceBookURL)
    }

    // 关于删除评论的axios
    const deleteCom = (index) => {
      if (state.user_id == '') {
        ElNotification({
          title: 'Warning',
          message: 'You have to log in first!',
          type: 'warning',
        })
      } else {
        try {
          axios
            .get(
              '/moapi/comment/delete_comment' +
                `?user_id=` +
                state.user_id +
                `&movie_id=` +
                movieId.value
            )
            .then((result) => {
              console.log('这是删除评论的result:', result)
              state.comments.splice(index, 1)
              if (result.data.message == 'success') {
                ElNotification({
                  title: 'Success',
                  message: 'Delete the comment success!',
                  type: 'success',
                })
              }
            })
        } catch (error) {
          console.error(error)
        }
      }
    }

    // 关于添加ban user的axios
    const banCom = (index, banId) => {
      if (state.user_id == '') {
        ElNotification({
          title: 'Warning',
          message: 'You have to log in first!',
          type: 'warning',
        })
      } else {
        console.log('banid', banId)
        try {
          axios
            .get(
              '/moapi/comment/add_banned_list' +
                `?user_id=` +
                state.user_id +
                `&banned_user_id=` +
                banId
            )
            .then((result) => {
              console.log('这是添加ban的result:', result)
              let res = state.comments.filter((item) => {
                return item.user_id != banId
              })
              state.comments = res
              console.log('new common', res)
              console.log('new comments', state.comments)

              // state.comments.splice(index, 1)
              if (result.data.message == 'success') {
                ElNotification({
                  title: 'Success',
                  message: 'Ban the user success!',
                  type: 'success',
                })
              }
            })
        } catch (error) {
          console.error(error)
        }
      }
    }

    // 跳转到其他人的wishlist页面
    function toOtherWishList(id) {
      console.log('loggggg', id)

      router.push({
        name: 'otherWishList',
        params: { id: id },
      })
    }

    // 关于添加到收藏夹的axios
    const addWishlist = async () => {
      if (state.user_id == '') {
        ElNotification({
          title: 'Warning',
          message: 'You have to log in first!',
          type: 'warning',
        })
      } else {
        console.log('toggleWish:', toggleWish)
        if (toggleWish.value) {
          try {
            const wishlist = await axios.get(
              '/moapi/user_edit/add_liked_list' +
                `?user_id=` +
                state.user_id +
                `&movie_id=` +
                movieId.value
            )
            if (wishlist.status == 200) {
              ElNotification({
                title: 'Add Success',
                message: 'Add to wish list success!',
                type: 'success',
              })
            }
          } catch (error) {
            console.error('ero', error)
          }
        } else {
          try {
            const wishlist = await axios.get(
              '/moapi/user_edit/delete_liked_list' +
                `?user_id=` +
                state.user_id +
                `&movie_id=` +
                movieId.value
            )
            if (wishlist.status == 200) {
              ElNotification({
                title: 'Remove Success',
                message: 'Remove from wish list success!',
                type: 'success',
              })
            }
          } catch (error) {
            console.error('ero', error)
          }
        }
        toggleWish.value = !toggleWish.value
      }
    }

    // 链接API就把下面的打开的结束部分

    return {
      detailList,
      toDirector,
      value,
      colors,
      state,
      addComment,
      addWishlist,
      toggleWish,
      deleteCom,
      banCom,
      directorList,
      toDirector,

      detailList,
      videoUrl,
      text,
      toDetail,
      trailerState,
      getTrailer,
      closeTrailer,
      buttonRef,
      popoverRef,
      onClickOutside,
      toTwitter,
      toFacebook,
      toTelegram,
      toOtherWishList,
    }
  },
}
</script>

<style lang="less" scoped>
// basic info part start
span {
  display: inline-block;
}
.my-movinfo {
  height: 500px;
}
.my-button-share {
  position: absolute;
  right: 0px;
}
.my-infobuttons {
  width: 60%;
  // background-color: pink;
  bottom: 0;
}
.shareDiv {
  width: 300px;
  height: 300px;
  background-color: pink;
}
.my-button-wishlist {
  width: 180px;
  height: 50px;
  line-height: 50px;
  font-size: 20px;
  font-weight: 600;
  border-radius: 5px;
  // border: #d19439 1px solid;
  background-color: #d6850b;
}
.my-button-wishlist:hover {
  background-color: #e7b871;
}
.my-imgheight {
  height: 500px;
}
.my-button-share:hover svg path {
  fill: #d9a24e;
}
hr {
  height: 1px;
  background-color: rgb(81, 80, 78);
  border: none;
}
// 导演样式
.my-director-ul {
  display: flex;
  li {
    margin-right: 15px;
  }
}
.my-director:hover {
  cursor: pointer;
  color: #d9a24e;
  border-bottom: 1px solid #d9a24e;
}

// share dialog start
.share-svg {
  display: flex;
  svg:hover {
    cursor: pointer;
    transform: scale(1.2);
    transition: transform 0.3s ease-in-out;
  }
}
// basic info part end

// cast part start
.my-castpart {
  height: 380px;
}
.scrollbar-flex-content {
  display: flex;
}
.scrollbar-demo-item {
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 180px;
  height: 350px;
  margin-right: 15px;
  text-align: center;
  border-radius: 4px;
  color: var(--el-color-danger);
}
.movieCast li img {
  width: 180px;
  height: 255px;
}
.movieCast li span {
  display: inline-block;
  height: 30px;
  width: 100%;
  // background-color: pink;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
  -o-text-overflow: ellipsis;
}
/deep/ .el-scrollbar__thumb {
  height: 10px !important;
  background-color: white; /* 设置轨道背景色 */
  // margin-top: 10px;
}
// cast part end

// similar part start
.my-similarpart {
  height: 450px;
}
.scrollbar-demo-item2 {
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 250px;
  height: auto;
  margin-right: 15px;
  // text-align: center;
  border-radius: 4px;
  color: var(--el-color-danger);
}
.movSimilar img {
  width: 250px;
  height: 350px;
}
.my-similar-div {
  height: 30px;
  width: 100%;
  // background-color: pink;
}
.my-similar-title {
  width: 70%;
  overflow: hidden; /* 隐藏容器溢出内容 */
  display: -webkit-box; /* 将容器设置为块级弹性容器 */
  -webkit-box-orient: vertical; /* 设置块级容器的方向为垂直方向 */
  -webkit-line-clamp: 2; /* 显示两行文本 */
}
// similar part end
// review part start
.my-commentPart {
  margin-bottom: 50px;
}
.my-button-submit {
  float: right;
  margin-top: 30px;
  width: 100px;
  height: 50px;
  line-height: 50px;
  font-size: 20px;
  font-weight: 600;
  border-radius: 5px;
  background-color: #d6850b;
}
.my-button-submit:active {
  transform: translateY(2px);
}
.youtube {
  position: absolute;
  // width: 1200px;
  // height: 600px;
  height: 115%;
  width: 100%;
  z-index: 999;
  left: 0px;
  top: 0px;
}
// rating part
.demo-rate-block {
  position: relative;
  padding: 30px 0;
  text-align: center;
  border-right: solid 1px var(--el-border-color);
  display: inline-block;
  width: 320px;
  box-sizing: border-box;
  // background-color: purple;
}
.demo-rate-block:last-child {
  border-right: none;
}
.demo-rate-block .demonstration {
  display: block;
  color: var(--el-text-color-secondary);
  font-size: 14px;
  margin-bottom: 20px;
}
/deep/ .el-rate .el-rate__icon {
  font-size: 50px;
}
/deep/ .demo-rate-block {
  border-right: none;
  text-align: left;
}
.rateText {
  position: absolute;
  right: 0px;
  bottom: 39px;
  font-size: 25px;
  font-weight: 600;
  color: #edaa54;
  // background-color: pink;
}

// comment list 评论列表样式
.my-comList {
  position: relative;
  display: flex;
  margin-bottom: 30px;
  // background-color: pink;
}
.avator {
  width: 70px;
  height: 70px;
  border-radius: 50%;
}
.com_usertext {
  margin-left: 20px;
  font-size: 20px;
  small {
    color: rgb(204, 207, 209);
  }
  span {
    margin-left: 10px;
    color: #edaa54;
  }
}
.bandiv {
  display: none;
  position: absolute;
  right: 30px;
  top: 23px;
  color: rgb(188, 183, 183);
  font-size: 20px;
  // background-color: purple;
}
.deletdiv {
  display: none;
  position: absolute;
  right: 18px;
  top: 23px;
  color: rgb(188, 183, 183);
  font-size: 20px;
}
.my-comList:hover .bandiv {
  display: block;
}
.my-comList:hover .deletdiv {
  display: block;
}
.bandiv:hover {
  color: white;
  cursor: pointer;
}
.deletdiv:hover {
  color: white;
  cursor: pointer;
}
.my-comment-name:hover {
  color: #d6850b;
  text-decoration: underline;
  cursor: pointer;
}
.my-comment-text {
  font-size: 20px;
  letter-spacing: 1px;
}

// 删除列表的过渡动画
.v-enter,
.v-leave-to {
  opacity: 0;
  transform: translateY(70px);
}
.v-enter-active,
.v-leave-active {
  opacity: 1;
  transition: all 3s ease;
}
.v-move {
  /*下面的 .v-move和.v-leave-active 配合使用，能够实现列表后续的元素渐渐飘上来的效果*/
  transition: all 2s ease;
}
.v-leave-active {
  position: absolute;
}
// review part end
</style>
