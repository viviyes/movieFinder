<template>
  <div class="text-white w-11/12 m-auto mt-36">
    <!-- Movie basic info -->
    <div class="flex relative my-movinfo">
      <img :src="detailList.image" alt class="rounded-2xl my-imgheight" />
      <div class="ml-20">
        <h1 class="text-8xl font-semibold">{{detailList.title}}</h1>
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
        <!-- the role of countries -->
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
          <!-- <span class="mx-5 text-gray-400">|</span>
          <span>
            <span class="text-gray-500">Length:</span> {{detailList.runtimeStr}}
          </span>-->
        </div>
        <!-- The director -->
        <div class="text-4xl mt-20 flex">
          <span class="text-gray-500 mr-3">Directors:</span>
          {{detailList.directors}}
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
          <button class="my-button-wishlist">
            <svg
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
            Wish List
          </button>
          <!-- add a review button -->
          <button class="ml-20 my-button-wishlist">
            <svg
              t="1678709135419"
              class="inline mr-3 icon"
              viewBox="0 0 1024 1024"
              version="1.1"
              xmlns="http://www.w3.org/2000/svg"
              p-id="11525"
              width="26"
              height="26"
            >
              <path
                d="M552.83712 821.8112a25.6 25.6 0 0 0 25.6 25.6h389.18144c14.14144 0 25.6-11.45856 25.6-25.6s-11.45856-25.6-25.6-25.6h-389.18144a25.6 25.6 0 0 0-25.6 25.6z m414.78144 113.13152H393.48224c-14.14144 0-25.6 11.45856-25.6 25.6s11.45856 25.6 25.6 25.6h574.13632c14.14144 0 25.6-11.45856 25.6-25.6s-11.45856-25.6-25.6-25.6zM412.64128 840.96c0.29696-0.3072 0.512-0.6656 0.79872-0.99328 0.64512-0.59392 1.37216-1.18784 1.95584-1.78176l410.66496-410.65472c0.01024 0 0.02048-0.01024 0.03072-0.02048l0.02048-0.03072 76.58496-76.58496c32.12288-32.12288 49.8176-74.83392 49.8176-120.25856s-17.70496-88.13568-49.8176-120.25856l-22.70208-22.70208c-32.12288-32.13312-74.84416-49.8176-120.25856-49.8176s-88.12544 17.69472-120.25856 49.8176l-487.30112 487.31136c-0.58368 0.57344-1.14688 1.30048-1.72032 1.91488-0.32768 0.29696-0.70656 0.52224-1.03424 0.83968a25.8048 25.8048 0 0 0-2.75456 3.35872l-0.27648 0.33792c-0.09216 0.14336-0.21504 0.26624-0.29696 0.4096-57.78432 71.69024-109.01504 329.3184-114.85184 359.424a25.60512 25.60512 0 0 0 31.21152 29.73696c28.98944-7.09632 278.528-69.39648 347.38176-127.77472 0.96256-0.7168 1.93536-1.40288 2.80576-2.27328z m-208.90624-245.11488l377.25184-377.25184 190.80192 190.8224-377.2416 377.2416-190.81216-190.81216z m471.94112-471.9616c22.45632-22.44608 52.30592-34.816 84.06016-34.816s61.60384 12.36992 84.04992 34.816l22.71232 22.71232c22.44608 22.44608 34.816 52.29568 34.816 84.04992s-12.36992 61.60384-34.816 84.04992l-58.5216 58.5216-190.80192-190.8224 58.50112-58.51136zM171.73504 636.25216l182.85568 182.86592c-55.66464 30.9248-174.42816 68.096-264.93952 92.09856 20.16256-94.13632 52.6848-217.86624 82.08384-274.96448z"
                fill="#ffffff"
                p-id="11526"
              />
            </svg>
            My Review
          </button>
          <!-- share button -->
          <button class="float-right mr-10 mt-3 absolute my-button-share">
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
    </div>
    <hr class="my-20" />
    <!-- Cast part start-->
    <div class="movieCast">
      <h1 class="text-white text-7xl font-semibold mb-12">Cast</h1>
      <el-scrollbar class="my-castpart">
        <ul class="scrollbar-flex-content flex items-start">
          <li
            v-for="(actor,index) in actorList"
            :key="index"
            v-show="index<10"
            class="scrollbar-demo-item flex-col"
          >
            <img :src="actor.image" class="my-cast-img hover:opacity-75 transition ease-in-out" alt />
            <span class="text-white text-4xl mt-5">{{actor.name}}</span>
            <span class="text-white text-4xl mt-2">({{actor.asCharacter}})</span>
          </li>
        </ul>
      </el-scrollbar>
    </div>
    <!-- Cast part end-->
    <!-- Similar part start -->
    <div class="movSimilar">
      <h1 class="text-white text-7xl font-semibold mb-12 mt-20">Related</h1>
      <el-scrollbar class="my-similarpart">
        <ul class="scrollbar-flex-content">
          <li
            v-for="(similar,index) in similarList"
            :key="index"
            class="scrollbar-demo-item2 flex-col"
          >
            <img :src="similar.image" class="hover:opacity-75 transition ease-in-out" alt />
            <div class="my-similar-div mt-5">
              <span class="text-white text-4xl mx-3 float-left my-similar-title">{{similar.title}}</span>
              <span class="text-3xl mx-3 mr-5 float-right text-yellow-400">{{similar.imDbRating}}</span>
            </div>
          </li>
        </ul>
      </el-scrollbar>
    </div>
    <!-- Similar part end -->

    <!-- review part start -->
    <div class="my-commentPart">
      <h1 class="text-white text-7xl font-semibold mb-12 mt-20">Review</h1>
      <el-input
        v-model="textarea"
        maxlength="30"
        placeholder="Please input"
        show-word-limit
        type="textarea"
      />
      <button class="my-button-submit">Submit</button>
    </div>
    <!-- review part end -->
  </div>
</template>



<script>
import { ref, onMounted } from 'vue'
import axios from 'axios'

import { useRouter } from 'vue-router'

export default {
  name: 'MovdetailView',
  components: {},
  setup() {
    const detailList = ref({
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
    const actorList = ref([])
    const similarList = ref([])
    const textarea = ref('')
    const text = ref('')
    const movieId = ref('')
    onMounted(() => {
      const $router = useRouter()
      movieId.value = $router.currentRoute.value.params.id
      console.log('$router:', movieId.value)
      axios
        .get('https://imdb-api.com/en/API/Title/k_4zq1ilzi/' + movieId.value)
        .then((result) => {
          detailList.value = result.data
          // console.log('reslut',detailList.value);
          // console.log('actorList1',detailList.value.actorList);
          // console.log('similars1',detailList.value.similars);
          detailList.value.actorList.forEach((element) => {
            actorList.value.push(element)
          })
          detailList.value.similars.forEach((element) => {
            similarList.value.push(element)
          })
        })
      //     // console.log('api',apiList);

      // console.log('value', detailList.value) 【this is for try】

      // console.log('actorList2',actorList.value);
      // console.log('similars2',similarList.value);
    })
    return {
      detailList,
      actorList,
      similarList,
      textarea,
      text,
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
  right: -300px;
}
.my-infobuttons {
  bottom: 0;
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
// review part start
</style>
