<template>
  <div class="PopularmovCom">
    <h3 class="text-5xl text-opacity-95 font-bold mt-16 mb-5 ml-2 float-left">In Theater</h3>
    <div class="clear-left"></div>
    <div class="m-auto flex-auto grid grid-cols-1 sm:grid-cols-4 gap-4">
      <!-- The movie item part -->
      <div class="movie-item" v-for="movie in apiList" :key="movie.id">
        <!-- <router-link to="`/movdetail?id=${movie.id}`" > -->
          <div class="text-white" @click="toDetail(movie.id)">
            <img :src="movie.image" class="hover:opacity-75 transition ease-in-out" alt />
            <span class="text-4xl mx-3 my-2.5 float-left my-movtitle">
              {{movie.title}}
            </span>
            <span class="text-3xl mx-3 my-2.5 mr-10 float-right text-yellow-400">{{movie.imDbRating}}</span>
          </div>
        <!-- </router-link> -->
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router';

export default {
  name: 'PopularmovCom',
  setup() {
    const apiList = ref([
      {
        id: 'tt17663992',
        title: 'Scream VI',
        fullTitle: 'Scream VI (2023)',
        year: '2023',
        releaseState: '10 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BODBjM2M4YTQtNmJlMS00MGU2LWI4ZGYtZTA1MzdmZDAyMjFkXkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '122',
        runtimeStr: '122 mins',
        plot: 'In the next installment, the survivors of the Ghostface killings leave Woodsboro behind and start a fresh chapter in New York City.',
        contentRating: 'R',
        imDbRating: '7.4',
        imDbRatingCount: '17192',
        metacriticRating: '61',
        genres: 'Horror, Mystery, Thriller',
        genreList: [
          {
            key: 'Horror',
            value: 'Horror',
          },
          {
            key: 'Mystery',
            value: 'Mystery',
          },
          {
            key: 'Thriller',
            value: 'Thriller',
          },
        ],
        directors: 'Matt Bettinelli-Olpin, Tyler Gillett',
        directorList: [
          {
            id: 'nm2366012',
            name: 'Matt Bettinelli-Olpin',
          },
          {
            id: 'nm2419470',
            name: 'Tyler Gillett',
          },
        ],
        stars:
          'Courteney Cox, Melissa Barrera, Jenna Ortega, Jasmin Savoy Brown',
        starList: [
          {
            id: 'nm0001073',
            name: 'Courteney Cox',
          },
          {
            id: 'nm4574440',
            name: 'Melissa Barrera',
          },
          {
            id: 'nm4911194',
            name: 'Jenna Ortega',
          },
          {
            id: 'nm5506401',
            name: 'Jasmin Savoy Brown',
          },
        ],
      },
      {
        id: 'tt11145118',
        title: 'Creed III',
        fullTitle: 'Creed III (2023)',
        year: '2023',
        releaseState: '03 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BYWY1ZDY4MmQtYjhiYS00N2QwLTk1NzgtOWI2YzUwZThjNDYwXkEyXkFqcGdeQXVyMDM2NDM2MQ@@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '116',
        runtimeStr: '116 mins',
        plot: 'Adonis has been thriving in both his career and family life, but when a childhood friend and former boxing prodigy resurfaces, the face-off is more than just a fight.',
        contentRating: 'PG-13',
        imDbRating: '7.3',
        imDbRatingCount: '19538',
        metacriticRating: '73',
        genres: 'Drama, Sport',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Sport',
            value: 'Sport',
          },
        ],
        directors: 'Michael B. Jordan',
        directorList: [
          {
            id: 'nm0430107',
            name: 'Michael B. Jordan',
          },
        ],
        stars:
          'Michael B. Jordan, Tessa Thompson, Jonathan Majors, Wood Harris',
        starList: [
          {
            id: 'nm0430107',
            name: 'Michael B. Jordan',
          },
          {
            id: 'nm1935086',
            name: 'Tessa Thompson',
          },
          {
            id: 'nm3718007',
            name: 'Jonathan Majors',
          },
          {
            id: 'nm0365445',
            name: 'Wood Harris',
          },
        ],
      },
      {
        id: 'tt6710474',
        title: 'Everything Everywhere All at Once',
        fullTitle: 'Everything Everywhere All at Once (2022)',
        year: '2022',
        releaseState: '08 Apr 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BYTdiOTIyZTQtNmQ1OS00NjZlLWIyMTgtYzk5Y2M3ZDVmMDk1XkEyXkFqcGdeQXVyMTAzMDg4NzU0._V1_Ratio0.6890_AL_.jpg',
        runtimeMins: '139',
        runtimeStr: '139 mins',
        plot: 'A middle-aged Chinese immigrant is swept up into an insane adventure in which she alone can save existence by exploring other universes and connecting with the lives she could have led.',
        contentRating: 'R',
        imDbRating: '8',
        imDbRatingCount: '363700',
        metacriticRating: '81',
        genres: 'Action, Adventure, Comedy',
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
            key: 'Comedy',
            value: 'Comedy',
          },
        ],
        directors: 'Daniel Kwan, Daniel Scheinert',
        directorList: [
          {
            id: 'nm3453283',
            name: 'Daniel Kwan',
          },
          {
            id: 'nm3215397',
            name: 'Daniel Scheinert',
          },
        ],
        stars: 'Michelle Yeoh, Stephanie Hsu, Jamie Lee Curtis, Ke Huy Quan',
        starList: [
          {
            id: 'nm0000706',
            name: 'Michelle Yeoh',
          },
          {
            id: 'nm3513533',
            name: 'Stephanie Hsu',
          },
          {
            id: 'nm0000130',
            name: 'Jamie Lee Curtis',
          },
          {
            id: 'nm0702841',
            name: 'Ke Huy Quan',
          },
        ],
      },
      {
        id: 'tt14209916',
        title: 'Cocaine Bear',
        fullTitle: 'Cocaine Bear (2023)',
        year: '2023',
        releaseState: '24 Feb 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BODAwZDQ5ZjEtZDI1My00MTFiLTg0ZjUtOGE2YTBkOTdjODFhXkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '95',
        runtimeStr: '95 mins',
        plot: 'An oddball group of cops, criminals, tourists and teens converge on a Georgia forest where a huge black bear goes on a murderous rampage after unintentionally ingesting cocaine.',
        contentRating: 'R',
        imDbRating: '6.4',
        imDbRatingCount: '18735',
        metacriticRating: '54',
        genres: 'Comedy, Thriller',
        genreList: [
          {
            key: 'Comedy',
            value: 'Comedy',
          },
          {
            key: 'Thriller',
            value: 'Thriller',
          },
        ],
        directors: 'Elizabeth Banks',
        directorList: [
          {
            id: 'nm0006969',
            name: 'Elizabeth Banks',
          },
        ],
        stars: "Keri Russell, Alden Ehrenreich, O'Shea Jackson Jr., Ray Liotta",
        starList: [
          {
            id: 'nm0005392',
            name: 'Keri Russell',
          },
          {
            id: 'nm2403277',
            name: 'Alden Ehrenreich',
          },
          {
            id: 'nm6578009',
            name: "O'Shea Jackson Jr.",
          },
          {
            id: 'nm0000501',
            name: 'Ray Liotta',
          },
        ],
      },
      {
        id: 'tt13833688',
        title: 'The Whale',
        fullTitle: 'The Whale (2022)',
        year: '2022',
        releaseState: '21 Dec 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BZDQ4Njg4YTctNGZkYi00NWU1LWI4OTYtNmNjOWMyMjI1NWYzXkEyXkFqcGdeQXVyMTA3MDk2NDg2._V1_Ratio0.6986_AL_.jpg',
        runtimeMins: '117',
        runtimeStr: '117 mins',
        plot: 'A reclusive, morbidly obese English teacher attempts to reconnect with his estranged teenage daughter.',
        contentRating: 'R',
        imDbRating: '7.8',
        imDbRatingCount: '85492',
        metacriticRating: '60',
        genres: 'Drama',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Darren Aronofsky',
        directorList: [
          {
            id: 'nm0004716',
            name: 'Darren Aronofsky',
          },
        ],
        stars: 'Brendan Fraser, Sadie Sink, Ty Simpkins, Hong Chau',
        starList: [
          {
            id: 'nm0000409',
            name: 'Brendan Fraser',
          },
          {
            id: 'nm5584750',
            name: 'Sadie Sink',
          },
          {
            id: 'nm1339223',
            name: 'Ty Simpkins',
          },
          {
            id: 'nm2186865',
            name: 'Hong Chau',
          },
        ],
      },
      {
        id: 'tt12261776',
        title: '65',
        fullTitle: '65 (2023)',
        year: '2023',
        releaseState: '10 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BYzFhM2M1MDUtNDhmNC00YzEzLThiMzctYWYxZTc0MGJhNWYyXkEyXkFqcGdeQXVyMTUzMTg2ODkz._V1_Ratio0.7943_AL_.jpg',
        runtimeMins: '93',
        runtimeStr: '93 mins',
        plot: "An astronaut crash lands on a mysterious planet only to discover he's not alone.",
        contentRating: 'PG-13',
        imDbRating: '5.7',
        imDbRatingCount: '4771',
        metacriticRating: '40',
        genres: 'Action, Adventure, Drama',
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
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Scott Beck, Bryan Woods',
        directorList: [
          {
            id: 'nm1399714',
            name: 'Scott Beck',
          },
          {
            id: 'nm1456816',
            name: 'Bryan Woods',
          },
        ],
        stars: 'Adam Driver, Ariana Greenblatt, Chloe Coleman, Nika King',
        starList: [
          {
            id: 'nm3485845',
            name: 'Adam Driver',
          },
          {
            id: 'nm7567556',
            name: 'Ariana Greenblatt',
          },
          {
            id: 'nm5668548',
            name: 'Chloe Coleman',
          },
          {
            id: 'nm1519739',
            name: 'Nika King',
          },
        ],
      },
      {
        id: 'tt10954600',
        title: 'Ant-Man and the Wasp: Quantumania',
        fullTitle: 'Ant-Man and the Wasp: Quantumania (2023)',
        year: '2023',
        releaseState: '17 Feb 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BODZhNzlmOGItMWUyYS00Y2Q5LWFlNzMtM2I2NDFkM2ZkYmE1XkEyXkFqcGdeQXVyMTU5OTA4NTIz._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '124',
        runtimeStr: '124 mins',
        plot: 'Scott Lang and Hope Van Dyne, along with Hank Pym and Janet Van Dyne, explore the Quantum Realm, where they interact with strange creatures and embark on an adventure that goes beyond the limits of what they thought was possible.',
        contentRating: 'PG-13',
        imDbRating: '6.5',
        imDbRatingCount: '85608',
        metacriticRating: '48',
        genres: 'Action, Adventure, Comedy',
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
            key: 'Comedy',
            value: 'Comedy',
          },
        ],
        directors: 'Peyton Reed',
        directorList: [
          {
            id: 'nm0715636',
            name: 'Peyton Reed',
          },
        ],
        stars:
          'Paul Rudd, Evangeline Lilly, Michael Douglas, Michelle Pfeiffer',
        starList: [
          {
            id: 'nm0748620',
            name: 'Paul Rudd',
          },
          {
            id: 'nm1431940',
            name: 'Evangeline Lilly',
          },
          {
            id: 'nm0000140',
            name: 'Michael Douglas',
          },
          {
            id: 'nm0000201',
            name: 'Michelle Pfeiffer',
          },
        ],
      },
      {
        id: 'tt7985704',
        title: 'Operation Fortune: Ruse de guerre',
        fullTitle: 'Operation Fortune: Ruse de guerre (2023)',
        year: '2023',
        releaseState: '03 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BNjcxOTJhZTEtMWFiYi00NTkwLTlkMzktZDQwMGQ0ZjM3YWU2XkEyXkFqcGdeQXVyMTAxNzQ1NzI@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '114',
        runtimeStr: '114 mins',
        plot: "Special agent Orson Fortune and his team of operatives recruit one of Hollywood's biggest movie stars to help them on an undercover mission when the sale of a deadly new weapons technology threatens to disrupt the world order.",
        contentRating: 'R',
        imDbRating: '6.5',
        imDbRatingCount: '18664',
        metacriticRating: '50',
        genres: 'Action, Comedy, Thriller',
        genreList: [
          {
            key: 'Action',
            value: 'Action',
          },
          {
            key: 'Comedy',
            value: 'Comedy',
          },
          {
            key: 'Thriller',
            value: 'Thriller',
          },
        ],
        directors: 'Guy Ritchie',
        directorList: [
          {
            id: 'nm0005363',
            name: 'Guy Ritchie',
          },
        ],
        stars: 'Jason Statham, Aubrey Plaza, Cary Elwes, Hugh Grant',
        starList: [
          {
            id: 'nm0005458',
            name: 'Jason Statham',
          },
          {
            id: 'nm2201555',
            name: 'Aubrey Plaza',
          },
          {
            id: 'nm0000144',
            name: 'Cary Elwes',
          },
          {
            id: 'nm0000424',
            name: 'Hugh Grant',
          },
        ],
      },
      {
        id: 'tt3704428',
        title: 'Elvis',
        fullTitle: 'Elvis (2022)',
        year: '2022',
        releaseState: '24 Jun 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BYzMzNTJjYmMtZTkxNS00MjI4LWI3YmQtOTQ4MDZjZDJlZjQyXkEyXkFqcGdeQXVyNjc0NzQzNTM@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '159',
        runtimeStr: '159 mins',
        plot: 'The life of American music icon Elvis Presley, from his childhood to becoming a rock and movie star in the 1950s while maintaining a complex relationship with his manager, Colonel Tom Parker.',
        contentRating: 'PG-13',
        imDbRating: '7.3',
        imDbRatingCount: '193412',
        metacriticRating: '64',
        genres: 'Biography, Drama, Music',
        genreList: [
          {
            key: 'Biography',
            value: 'Biography',
          },
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Music',
            value: 'Music',
          },
        ],
        directors: 'Baz Luhrmann',
        directorList: [
          {
            id: 'nm0525303',
            name: 'Baz Luhrmann',
          },
        ],
        stars: 'Tom Hanks, Austin Butler, Olivia DeJonge, Helen Thomson',
        starList: [
          {
            id: 'nm0000158',
            name: 'Tom Hanks',
          },
          {
            id: 'nm2581521',
            name: 'Austin Butler',
          },
          {
            id: 'nm4609822',
            name: 'Olivia DeJonge',
          },
          {
            id: 'nm0861013',
            name: 'Helen Thomson',
          },
        ],
      },
      {
        id: 'tt14444726',
        title: 'Tár',
        fullTitle: 'Tár (2022)',
        year: '2022',
        releaseState: '28 Oct 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BM2I0ZDcyYzItMGEyNi00YWVhLTlmNTQtOWVlYjE1ZGVhNWM0XkEyXkFqcGdeQXVyMTkxNjUyNQ@@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '158',
        runtimeStr: '158 mins',
        plot: 'Set in the international world of Western classical music, the film centers on Lydia Tár, widely considered one of the greatest living composer-conductors and the very first female director of a major German orchestra.',
        contentRating: 'R',
        imDbRating: '7.5',
        imDbRatingCount: '57191',
        metacriticRating: '92',
        genres: 'Drama, Music',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Music',
            value: 'Music',
          },
        ],
        directors: 'Todd Field',
        directorList: [
          {
            id: 'nm0276062',
            name: 'Todd Field',
          },
        ],
        stars: 'Cate Blanchett, Noémie Merlant, Nina Hoss, Sophie Kauer',
        starList: [
          {
            id: 'nm0000949',
            name: 'Cate Blanchett',
          },
          {
            id: 'nm4374524',
            name: 'Noémie Merlant',
          },
          {
            id: 'nm0396125',
            name: 'Nina Hoss',
          },
          {
            id: 'nm13154325',
            name: 'Sophie Kauer',
          },
        ],
      },
      {
        id: 'tt3915174',
        title: 'Puss in Boots: The Last Wish',
        fullTitle: 'Puss in Boots: The Last Wish (2022)',
        year: '2022',
        releaseState: '21 Dec 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BNjMyMDBjMGUtNDUzZi00N2MwLTg1MjItZTk2MDE1OTZmNTYxXkEyXkFqcGdeQXVyMTQ5NjA0NDM0._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '102',
        runtimeStr: '102 mins',
        plot: 'When Puss in Boots discovers that his passion for adventure has taken its toll and he has burned through eight of his nine lives, he launches an epic journey to restore them by finding the mythical Last Wish.',
        contentRating: 'PG',
        imDbRating: '7.9',
        imDbRatingCount: '97948',
        metacriticRating: '73',
        genres: 'Animation, Adventure, Comedy',
        genreList: [
          {
            key: 'Animation',
            value: 'Animation',
          },
          {
            key: 'Adventure',
            value: 'Adventure',
          },
          {
            key: 'Comedy',
            value: 'Comedy',
          },
        ],
        directors: 'Joel Crawford, Januel Mercado',
        directorList: [
          {
            id: 'nm3150455',
            name: 'Joel Crawford',
          },
          {
            id: 'nm2591093',
            name: 'Januel Mercado',
          },
        ],
        stars: 'Antonio Banderas, Salma Hayek, Harvey Guillén, Florence Pugh',
        starList: [
          {
            id: 'nm0000104',
            name: 'Antonio Banderas',
          },
          {
            id: 'nm0000161',
            name: 'Salma Hayek',
          },
          {
            id: 'nm2957490',
            name: 'Harvey Guillén',
          },
          {
            id: 'nm6073955',
            name: 'Florence Pugh',
          },
        ],
      },
      {
        id: 'tt14208870',
        title: 'The Fabelmans',
        fullTitle: 'The Fabelmans (2022)',
        year: '2022',
        releaseState: '23 Nov 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BZGM1MzczNmQtMjBmYS00NTRhLWI0MzctNTFkZDc4OGUyODdjXkEyXkFqcGdeQXVyMjMxOTE0ODA@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '151',
        runtimeStr: '151 mins',
        plot: 'Growing up in post-World War II era Arizona, young Sammy Fabelman aspires to become a filmmaker as he reaches adolescence, but soon discovers a shattering family secret and explores how the power of films can help him see the truth.',
        contentRating: 'PG-13',
        imDbRating: '7.6',
        imDbRatingCount: '73353',
        metacriticRating: '84',
        genres: 'Drama',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Steven Spielberg',
        directorList: [
          {
            id: 'nm0000229',
            name: 'Steven Spielberg',
          },
        ],
        stars: 'Michelle Williams, Gabriel LaBelle, Paul Dano, Judd Hirsch',
        starList: [
          {
            id: 'nm0931329',
            name: 'Michelle Williams',
          },
          {
            id: 'nm5450413',
            name: 'Gabriel LaBelle',
          },
          {
            id: 'nm0200452',
            name: 'Paul Dano',
          },
          {
            id: 'nm0002139',
            name: 'Judd Hirsch',
          },
        ],
      },
      {
        id: 'tt1630029',
        title: 'Avatar: The Way of Water',
        fullTitle: 'Avatar: The Way of Water (2022)',
        year: '2022',
        releaseState: '16 Dec 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BYjhiNjBlODctY2ZiOC00YjVlLWFlNzAtNTVhNzM1YjI1NzMxXkEyXkFqcGdeQXVyMjQxNTE1MDA@._V1_Ratio0.6986_AL_.jpg',
        runtimeMins: '192',
        runtimeStr: '192 mins',
        plot: "Jake Sully lives with his newfound family formed on the extrasolar moon Pandora. Once a familiar threat returns to finish what was previously started, Jake must work with Neytiri and the army of the Na'vi race to protect their home.",
        contentRating: 'PG-13',
        imDbRating: '7.8',
        imDbRatingCount: '315805',
        metacriticRating: '67',
        genres: 'Action, Adventure, Fantasy',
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
            key: 'Fantasy',
            value: 'Fantasy',
          },
        ],
        directors: 'James Cameron',
        directorList: [
          {
            id: 'nm0000116',
            name: 'James Cameron',
          },
        ],
        stars: 'Sam Worthington, Zoe Saldana, Sigourney Weaver, Stephen Lang',
        starList: [
          {
            id: 'nm0941777',
            name: 'Sam Worthington',
          },
          {
            id: 'nm0757855',
            name: 'Zoe Saldana',
          },
          {
            id: 'nm0000244',
            name: 'Sigourney Weaver',
          },
          {
            id: 'nm0002332',
            name: 'Stephen Lang',
          },
        ],
      },
      {
        id: 'tt10098448',
        title: 'Jesus Revolution',
        fullTitle: 'Jesus Revolution (2023)',
        year: '2023',
        releaseState: '24 Feb 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BZjQ4M2JiMTEtNDhiMi00OWM1LTkwMWEtODdjYTQxNWQyOTFiXkEyXkFqcGdeQXVyMjMxOTE0ODA@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '120',
        runtimeStr: '120 mins',
        plot: 'The true story of a national spiritual awakening in the early 1970s and its origins within a community of teenage hippies in Southern California.',
        contentRating: 'PG-13',
        imDbRating: '7.8',
        imDbRatingCount: '3609',
        metacriticRating: '46',
        genres: 'Drama',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Jon Erwin, Brent McCorkle',
        directorList: [
          {
            id: 'nm2296528',
            name: 'Jon Erwin',
          },
          {
            id: 'nm3634546',
            name: 'Brent McCorkle',
          },
        ],
        stars:
          'Joel Courtney, Jonathan Roumie, Kimberly Williams-Paisley, Anna Grace Barlow',
        starList: [
          {
            id: 'nm1525807',
            name: 'Joel Courtney',
          },
          {
            id: 'nm0745751',
            name: 'Jonathan Roumie',
          },
          {
            id: 'nm0931090',
            name: 'Kimberly Williams-Paisley',
          },
          {
            id: 'nm2953809',
            name: 'Anna Grace Barlow',
          },
        ],
      },
      {
        id: 'tt26537229',
        title: 'Demon Slayer: Kimetsu No Yaiba - To the Swordsmith Village',
        fullTitle:
          'Demon Slayer: Kimetsu No Yaiba - To the Swordsmith Village (2023)',
        year: '2023',
        releaseState: '03 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BZDZiZTZhMzgtYTY0ZC00OGUyLWE2NzgtMmM4MjA1YjUxN2YyXkEyXkFqcGdeQXVyMTA3MDk2NDg2._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '110',
        runtimeStr: '110 mins',
        plot: "All the Upper Rank Demons assemble at the Infinity Castle after Upper Six Demons' defeat.",
        contentRating: 'R',
        imDbRating: '6.6',
        imDbRatingCount: '1992',
        metacriticRating: '',
        genres: 'Animation, Action, Adventure',
        genreList: [
          {
            key: 'Animation',
            value: 'Animation',
          },
          {
            key: 'Action',
            value: 'Action',
          },
          {
            key: 'Adventure',
            value: 'Adventure',
          },
        ],
        directors: 'Haruo Sotozaki',
        directorList: [
          {
            id: 'nm1417038',
            name: 'Haruo Sotozaki',
          },
        ],
        stars: 'Zach Aguilar, Laila Berzins, Kira Buckland, Reba Buhr',
        starList: [
          {
            id: 'nm6450743',
            name: 'Zach Aguilar',
          },
          {
            id: 'nm5389637',
            name: 'Laila Berzins',
          },
          {
            id: 'nm2299231',
            name: 'Kira Buckland',
          },
          {
            id: 'nm4035204',
            name: 'Reba Buhr',
          },
        ],
      },
      {
        id: 'tt1745960',
        title: 'Top Gun: Maverick',
        fullTitle: 'Top Gun: Maverick (2022)',
        year: '2022',
        releaseState: '27 May 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BZWYzOGEwNTgtNWU3NS00ZTQ0LWJkODUtMmVhMjIwMjA1ZmQwXkEyXkFqcGdeQXVyMjkwOTAyMDU@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '130',
        runtimeStr: '130 mins',
        plot: "After thirty years, Maverick is still pushing the envelope as a top naval aviator, but must confront ghosts of his past when he leads TOP GUN's elite graduates on a mission that demands the ultimate sacrifice from those chosen to fly it.",
        contentRating: 'PG-13',
        imDbRating: '8.3',
        imDbRatingCount: '546716',
        metacriticRating: '78',
        genres: 'Action, Drama',
        genreList: [
          {
            key: 'Action',
            value: 'Action',
          },
          {
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Joseph Kosinski',
        directorList: [
          {
            id: 'nm2676052',
            name: 'Joseph Kosinski',
          },
        ],
        stars: 'Tom Cruise, Jennifer Connelly, Miles Teller, Val Kilmer',
        starList: [
          {
            id: 'nm0000129',
            name: 'Tom Cruise',
          },
          {
            id: 'nm0000124',
            name: 'Jennifer Connelly',
          },
          {
            id: 'nm1886602',
            name: 'Miles Teller',
          },
          {
            id: 'nm0000174',
            name: 'Val Kilmer',
          },
        ],
      },
      {
        id: 'tt15339570',
        title: 'Champions',
        fullTitle: 'Champions (2023)',
        year: '2023',
        releaseState: '10 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BOTYwMWJjZTgtMzJiNS00OGIzLWE1NDYtNjgwMDUwYjZiOTc5XkEyXkFqcGdeQXVyMTA2MDU0NjM5._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '124',
        runtimeStr: '124 mins',
        plot: 'A former minor-league basketball coach is ordered by the court to manage a team of players with intellectual disabilities. He soon realizes that despite his doubts, together, this team can go further than they ever imagined.',
        contentRating: 'PG-13',
        imDbRating: '7.1',
        imDbRatingCount: '794',
        metacriticRating: '50',
        genres: 'Comedy, Drama, Sport',
        genreList: [
          {
            key: 'Comedy',
            value: 'Comedy',
          },
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Sport',
            value: 'Sport',
          },
        ],
        directors: 'Bobby Farrelly',
        directorList: [
          {
            id: 'nm0125803',
            name: 'Bobby Farrelly',
          },
        ],
        stars: 'Woody Harrelson, Kaitlin Olson, Matt Cook, Ernie Hudson',
        starList: [
          {
            id: 'nm0000437',
            name: 'Woody Harrelson',
          },
          {
            id: 'nm0647698',
            name: 'Kaitlin Olson',
          },
          {
            id: 'nm3129512',
            name: 'Matt Cook',
          },
          {
            id: 'nm0001368',
            name: 'Ernie Hudson',
          },
        ],
      },
      {
        id: 'tt16280138',
        title: "Magic Mike's Last Dance",
        fullTitle: "Magic Mike's Last Dance (2023)",
        year: '2023',
        releaseState: '10 Feb 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BMTg4ZWZhODQtNWVhNC00NjA1LWJhZjgtZTFkY2JmNWJlYzU0XkEyXkFqcGdeQXVyMTUzMTg2ODkz._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '112',
        runtimeStr: '112 mins',
        plot: "Mike takes to the stage again, following a business deal that went bust, leaving him broke and taking bartender gigs in Florida. Mike heads to London with a wealthy socialite who lures him with an offer he can't refuse.",
        contentRating: 'R',
        imDbRating: '5.3',
        imDbRatingCount: '6882',
        metacriticRating: '52',
        genres: 'Comedy, Drama',
        genreList: [
          {
            key: 'Comedy',
            value: 'Comedy',
          },
          {
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Steven Soderbergh',
        directorList: [
          {
            id: 'nm0001752',
            name: 'Steven Soderbergh',
          },
        ],
        stars: 'Channing Tatum, Salma Hayek, Ayub Khan-Din, Jemelia George',
        starList: [
          {
            id: 'nm1475594',
            name: 'Channing Tatum',
          },
          {
            id: 'nm0000161',
            name: 'Salma Hayek',
          },
          {
            id: 'nm0451351',
            name: 'Ayub Khan-Din',
          },
          {
            id: 'nm14546933',
            name: 'Jemelia George',
          },
        ],
      },
      {
        id: 'tt8672856',
        title: 'Tu Jhoothi Main Makkaar',
        fullTitle: 'Tu Jhoothi Main Makkaar (2023)',
        year: '2023',
        releaseState: '08 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BNmZmYWFiYzAtY2RhMC00MDRiLWI1M2YtNzRkZGNmYTIwZDI4XkEyXkFqcGdeQXVyODE5NzE3OTE@._V1_Ratio0.6890_AL_.jpg',
        runtimeMins: '150',
        runtimeStr: '150 mins',
        plot: "Madness ensues when a 'player' in the world of romantic relationships finds a girl who's a worthy opponent, that believes love is a battle of wits.",
        contentRating: '',
        imDbRating: '6.9',
        imDbRatingCount: '9141',
        metacriticRating: '',
        genres: 'Comedy, Romance',
        genreList: [
          {
            key: 'Comedy',
            value: 'Comedy',
          },
          {
            key: 'Romance',
            value: 'Romance',
          },
        ],
        directors: 'Luv Ranjan, Rahul Mody, Anshul Sharma',
        directorList: [
          {
            id: 'nm3060331',
            name: 'Luv Ranjan',
          },
          {
            id: 'nm5303169',
            name: 'Rahul Mody',
          },
          {
            id: 'nm2395487',
            name: 'Anshul Sharma',
          },
        ],
        stars:
          'Shraddha Kapoor, Ranbir Kapoor, Hasleen Kaur, Anubhav Singh Bassi',
        starList: [
          {
            id: 'nm3601766',
            name: 'Shraddha Kapoor',
          },
          {
            id: 'nm1633541',
            name: 'Ranbir Kapoor',
          },
          {
            id: 'nm3843026',
            name: 'Hasleen Kaur',
          },
          {
            id: 'nm11811624',
            name: 'Anubhav Singh Bassi',
          },
        ],
      },
      {
        id: 'tt12447796',
        title: 'Unwelcome',
        fullTitle: 'Unwelcome (2022)',
        year: '2022',
        releaseState: '14 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BMzhiMGM5YTktOTlkNS00MmQ5LTg5NTUtYzg3ODVjN2VmMjAzXkEyXkFqcGdeQXVyMTAxNDE3MTE5._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '104',
        runtimeStr: '104 mins',
        plot: 'Married couple Maya and Jamie escape their urban nightmare to the tranquility of rural Ireland only to discover malevolent and murderous goblins lurking in the gnarled, ancient wood at the foot of their new garden.',
        contentRating: 'R',
        imDbRating: '4.9',
        imDbRatingCount: '1841',
        metacriticRating: '60',
        genres: 'Horror',
        genreList: [
          {
            key: 'Horror',
            value: 'Horror',
          },
        ],
        directors: 'Jon Wright',
        directorList: [
          {
            id: 'nm1229323',
            name: 'Jon Wright',
          },
        ],
        stars: 'Hannah John-Kamen, Douglas Booth, Colm Meaney, Kristian Nairn',
        starList: [
          {
            id: 'nm4789912',
            name: 'Hannah John-Kamen',
          },
          {
            id: 'nm3150488',
            name: 'Douglas Booth',
          },
          {
            id: 'nm0000538',
            name: 'Colm Meaney',
          },
          {
            id: 'nm3964231',
            name: 'Kristian Nairn',
          },
        ],
      },
      {
        id: 'tt15109082',
        title: 'The Quiet Girl',
        fullTitle: 'The Quiet Girl (2022)',
        year: '2022',
        releaseState: '13 May 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BYjljNGMzMjYtZTYwMS00NGMxLWIxY2UtM2E1N2FjZjBlN2MwXkEyXkFqcGdeQXVyMTUzMTg2ODkz._V1_Ratio0.6794_AL_.jpg',
        runtimeMins: '95',
        runtimeStr: '95 mins',
        plot: 'Rural Ireland 1981. A quiet, neglected girl is sent away from her dysfunctional family to live with foster parents for the summer. She blossoms in their care, but in this house where there are meant to be no secrets, she discovers one.',
        contentRating: 'PG-13',
        imDbRating: '7.7',
        imDbRatingCount: '9067',
        metacriticRating: '89',
        genres: 'Drama',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Colm Bairéad',
        directorList: [
          {
            id: 'nm2128139',
            name: 'Colm Bairéad',
          },
        ],
        stars:
          'Carrie Crowley, Andrew Bennett, Catherine Clinch, Michael Patric',
        starList: [
          {
            id: 'nm0189713',
            name: 'Carrie Crowley',
          },
          {
            id: 'nm0071585',
            name: 'Andrew Bennett',
          },
          {
            id: 'nm12787121',
            name: 'Catherine Clinch',
          },
          {
            id: 'nm2789088',
            name: 'Michael Patric',
          },
        ],
      },
      {
        id: 'tt12844910',
        title: 'Pathaan',
        fullTitle: 'Pathaan (2023)',
        year: '2023',
        releaseState: '25 Jan 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BM2QzM2JiNTMtYjU4Ny00MDZkLTk3MmUtYTRjMzVkZGJlNmYyXkEyXkFqcGdeQXVyMTUzNTgzNzM0._V1_Ratio0.7273_AL_.jpg',
        runtimeMins: '146',
        runtimeStr: '146 mins',
        plot: 'An Indian spy takes on the leader of a group of mercenaries who have nefarious plans to target his homeland.',
        contentRating: 'Not Rated',
        imDbRating: '6.4',
        imDbRatingCount: '124878',
        metacriticRating: '47',
        genres: 'Action, Adventure, Drama',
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
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Siddharth Anand',
        directorList: [
          {
            id: 'nm1893457',
            name: 'Siddharth Anand',
          },
        ],
        stars: 'Shah Rukh Khan, Deepika Padukone, John Abraham, Dimple Kapadia',
        starList: [
          {
            id: 'nm0451321',
            name: 'Shah Rukh Khan',
          },
          {
            id: 'nm2138653',
            name: 'Deepika Padukone',
          },
          {
            id: 'nm1303433',
            name: 'John Abraham',
          },
          {
            id: 'nm0438092',
            name: 'Dimple Kapadia',
          },
        ],
      },
      {
        id: 'tt12374656',
        title: 'Emily',
        fullTitle: 'Emily (2022)',
        year: '2022',
        releaseState: '2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BMWViZTkzY2YtZDE5OC00M2NkLWJiY2QtMTdhNmJlYTE4OTVlXkEyXkFqcGdeQXVyMTUzMTg2ODkz._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '130',
        runtimeStr: '130 mins',
        plot: '"Emily" imagines the transformative, exhilarating, and uplifting journey to womanhood of a rebel and a misfit, one of the world\'s most famous, enigmatic, and provocative writers, who died, too soon, at age 30.',
        contentRating: 'R',
        imDbRating: '6.9',
        imDbRatingCount: '3993',
        metacriticRating: '75',
        genres: 'Biography, Drama, Romance',
        genreList: [
          {
            key: 'Biography',
            value: 'Biography',
          },
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Romance',
            value: 'Romance',
          },
        ],
        directors: "Frances O'Connor",
        directorList: [
          {
            id: 'nm0640323',
            name: "Frances O'Connor",
          },
        ],
        stars:
          'Emma Mackey, Oliver Jackson-Cohen, Fionn Whitehead, Alexandra Dowling',
        starList: [
          {
            id: 'nm8076281',
            name: 'Emma Mackey',
          },
          {
            id: 'nm2719825',
            name: 'Oliver Jackson-Cohen',
          },
          {
            id: 'nm7887725',
            name: 'Fionn Whitehead',
          },
          {
            id: 'nm5093301',
            name: 'Alexandra Dowling',
          },
        ],
      },
      {
        id: 'tt8206398',
        title: 'The Magic Flute',
        fullTitle: 'The Magic Flute (2022)',
        year: '2022',
        releaseState: '17 Nov 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BZjg3MDY1N2ItMzZjZC00MTc0LThiYjYtYmFkNWNmODEyZDU0XkEyXkFqcGdeQXVyMTAxNzQ1NzI@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '115',
        runtimeStr: '115 mins',
        plot: 'Follows 17-year-old Tim Walker as he travels from London to the Austrian Alps to attend the legendary Mozart boarding school. There, he discovers a centuries-old forgotten passageway into the fantastic world of Mozart\'s "The Magic Flute."',
        contentRating: '',
        imDbRating: '6.3',
        imDbRatingCount: '207',
        metacriticRating: '',
        genres: 'Adventure, Fantasy, Musical',
        genreList: [
          {
            key: 'Adventure',
            value: 'Adventure',
          },
          {
            key: 'Fantasy',
            value: 'Fantasy',
          },
          {
            key: 'Musical',
            value: 'Musical',
          },
        ],
        directors: 'Florian Sigl',
        directorList: [
          {
            id: 'nm0797457',
            name: 'Florian Sigl',
          },
        ],
        stars: 'F. Murray Abraham, Iwan Rheon, Jeanne Goursaud, Amir Wilson',
        starList: [
          {
            id: 'nm0000719',
            name: 'F. Murray Abraham',
          },
          {
            id: 'nm3701064',
            name: 'Iwan Rheon',
          },
          {
            id: 'nm7016255',
            name: 'Jeanne Goursaud',
          },
          {
            id: 'nm9369780',
            name: 'Amir Wilson',
          },
        ],
      },
      {
        id: 'tt0056217',
        title: 'The Man Who Shot Liberty Valance',
        fullTitle: 'The Man Who Shot Liberty Valance (1962)',
        year: '1962',
        releaseState: '22 Apr 1962',
        image:
          'https://m.media-amazon.com/images/M/MV5BMGEyNzhkYzktMGMyZS00YzRiLWJlYjktZjJkOTU5ZDY0ZGI4XkEyXkFqcGdeQXVyNjUwNzk3NDc@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '123',
        runtimeStr: '123 mins',
        plot: 'A senator returns to a Western town for the funeral of an old friend and tells the story of his origins.',
        contentRating: 'Approved',
        imDbRating: '8.1',
        imDbRatingCount: '78129',
        metacriticRating: '94',
        genres: 'Drama, Western',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Western',
            value: 'Western',
          },
        ],
        directors: 'John Ford',
        directorList: [
          {
            id: 'nm0000406',
            name: 'John Ford',
          },
        ],
        stars: 'James Stewart, John Wayne, Vera Miles, Lee Marvin',
        starList: [
          {
            id: 'nm0000071',
            name: 'James Stewart',
          },
          {
            id: 'nm0000078',
            name: 'John Wayne',
          },
          {
            id: 'nm0587256',
            name: 'Vera Miles',
          },
          {
            id: 'nm0001511',
            name: 'Lee Marvin',
          },
        ],
      },
      {
        id: 'tt13482828',
        title: 'One Fine Morning',
        fullTitle: 'One Fine Morning (2022)',
        year: '2022',
        releaseState: '05 Oct 2022',
        image:
          'https://m.media-amazon.com/images/M/MV5BZDRmOWEyMzUtODE0NC00MWRmLTkwY2YtMDdkOTcwZmJkMzA2XkEyXkFqcGdeQXVyMTQyODg5MjQw._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '112',
        runtimeStr: '112 mins',
        plot: 'With a father suffering from neurodegenerative disease, a young woman lives with her eight-year-old daughter. While struggling to secure a decent nursing home, she runs into an unavailable friend with whom she embarks on an affair.',
        contentRating: 'R',
        imDbRating: '7',
        imDbRatingCount: '1796',
        metacriticRating: '85',
        genres: 'Drama, Romance',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Romance',
            value: 'Romance',
          },
        ],
        directors: 'Mia Hansen-Løve',
        directorList: [
          {
            id: 'nm0361135',
            name: 'Mia Hansen-Løve',
          },
        ],
        stars: 'Léa Seydoux, Pascal Greggory, Melvil Poupaud, Nicole Garcia',
        starList: [
          {
            id: 'nm2244205',
            name: 'Léa Seydoux',
          },
          {
            id: 'nm0339621',
            name: 'Pascal Greggory',
          },
          {
            id: 'nm0693799',
            name: 'Melvil Poupaud',
          },
          {
            id: 'nm0305368',
            name: 'Nicole Garcia',
          },
        ],
      },
      {
        id: 'tt11932678',
        title: 'Southern Gospel',
        fullTitle: 'Southern Gospel (2023)',
        year: '2023',
        releaseState: '10 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BZDdhZWEwYmMtZGJiZS00ODRmLTk3YjAtZGRlYjlkYTFjNTgwXkEyXkFqcGdeQXVyMTA3MDk2NDg2._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '109',
        runtimeStr: '109 mins',
        plot: "When a rock n roll star's life comes crashing down, he must fight his past demons to realize his childhood ambition of becoming a preacher.",
        contentRating: 'PG-13',
        imDbRating: '9.1',
        imDbRatingCount: '50',
        metacriticRating: '',
        genres: 'Biography, Drama, Music',
        genreList: [
          {
            key: 'Biography',
            value: 'Biography',
          },
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Music',
            value: 'Music',
          },
        ],
        directors: 'Jeffrey A. Smith',
        directorList: [
          {
            id: 'nm1979899',
            name: 'Jeffrey A. Smith',
          },
        ],
        stars: 'Emma Myers, Katelyn Nacon, Gary Weeks, Max Ehrich',
        starList: [
          {
            id: 'nm3528821',
            name: 'Emma Myers',
          },
          {
            id: 'nm5393649',
            name: 'Katelyn Nacon',
          },
          {
            id: 'nm0917314',
            name: 'Gary Weeks',
          },
          {
            id: 'nm1997824',
            name: 'Max Ehrich',
          },
        ],
      },
      {
        id: 'tt10483152',
        title: 'Unicorn Wars',
        fullTitle: 'Unicorn Wars (2022)',
        year: '2022',
        releaseState: '10 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BZTdhM2Q3YTQtNzg4Yi00MWI5LWIyODEtZDZkNjllZDYxYjg1XkEyXkFqcGdeQXVyODEwMTc2ODQ@._V1_Ratio0.7081_AL_.jpg',
        runtimeMins: '80',
        runtimeStr: '80 mins',
        plot: 'War-hungry teddy bears journey from bootcamp to the psychedelic terrors of the Magic Forest in this darkly beautiful horror animation.',
        contentRating: 'TV-MA',
        imDbRating: '6.8',
        imDbRatingCount: '528',
        metacriticRating: '73',
        genres: 'Animation, Action, Comedy',
        genreList: [
          {
            key: 'Animation',
            value: 'Animation',
          },
          {
            key: 'Action',
            value: 'Action',
          },
          {
            key: 'Comedy',
            value: 'Comedy',
          },
        ],
        directors: 'Alberto Vázquez',
        directorList: [
          {
            id: 'nm4180240',
            name: 'Alberto Vázquez',
          },
        ],
        stars: 'Jon Goiri, Jaione Insausti, Ramón Barea, Txema Regalado',
        starList: [
          {
            id: 'nm4602730',
            name: 'Jon Goiri',
          },
          {
            id: 'nm3804684',
            name: 'Jaione Insausti',
          },
          {
            id: 'nm0054381',
            name: 'Ramón Barea',
          },
          {
            id: 'nm3891306',
            name: 'Txema Regalado',
          },
        ],
      },
      {
        id: 'tt6143982',
        title: 'Saturday Afternoon',
        fullTitle: 'Saturday Afternoon (2019)',
        year: '2019',
        releaseState: '10 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BMThkOTU4NzAtZWRhYS00MzUxLWJkOGEtNzYxNmVmNzI4YmUyXkEyXkFqcGdeQXVyOTc3MjQ5ODQ@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '83',
        runtimeStr: '83 mins',
        plot: 'An unprecedented terrorist attack takes place in a peaceful café in the center of Dhaka, capital of Bangladesh, on a nice Saturday afternoon. The terrorists use religion to divide and to ... See full summary',
        contentRating: '',
        imDbRating: '8.1',
        imDbRatingCount: '127',
        metacriticRating: '',
        genres: 'Drama, Thriller',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Thriller',
            value: 'Thriller',
          },
        ],
        directors: 'Mostofa Sarwar Farooki',
        directorList: [
          {
            id: 'nm3618781',
            name: 'Mostofa Sarwar Farooki',
          },
        ],
        stars:
          'Parambrata Chattopadhyay, Nusrat Imrose Tisha, Manoj Kumar Pramanik, Eyad Hourani',
        starList: [
          {
            id: 'nm1913625',
            name: 'Parambrata Chattopadhyay',
          },
          {
            id: 'nm3618131',
            name: 'Nusrat Imrose Tisha',
          },
          {
            id: 'nm9034224',
            name: 'Manoj Kumar Pramanik',
          },
          {
            id: 'nm5647594',
            name: 'Eyad Hourani',
          },
        ],
      },
      {
        id: 'tt15415924',
        title: 'Agilan',
        fullTitle: 'Agilan (2023)',
        year: '2023',
        releaseState: '10 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BMjc5NzA0MDYtMmIyZS00NDAyLTlmMTctZTNkNWZkZWQyNDYyXkEyXkFqcGdeQXVyMTUyNjIwMDEw._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '133',
        runtimeStr: '133 mins',
        plot: 'A Crane operator doubles up as the leader of illegal trades happening in the harbour. What happens when he clashes with a fellow gangster, Gokul?',
        contentRating: '',
        imDbRating: '5.7',
        imDbRatingCount: '170',
        metacriticRating: '',
        genres: 'Action, Drama, Thriller',
        genreList: [
          {
            key: 'Action',
            value: 'Action',
          },
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Thriller',
            value: 'Thriller',
          },
        ],
        directors: 'N. Kalyanakrishnan',
        directorList: [
          {
            id: 'nm6314940',
            name: 'N. Kalyanakrishnan',
          },
        ],
        stars: 'Tarun Arora, Boxer Dheena, Rachit Jadoun, Chirag Jani',
        starList: [
          {
            id: 'nm1595577',
            name: 'Tarun Arora',
          },
          {
            id: 'nm8525201',
            name: 'Boxer Dheena',
          },
          {
            id: 'nm12612881',
            name: 'Rachit Jadoun',
          },
          {
            id: 'nm8592143',
            name: 'Chirag Jani',
          },
        ],
      },
      {
        id: 'tt26691376',
        title: 'Martyr or Murderer',
        fullTitle: 'Martyr or Murderer (2023)',
        year: '2023',
        releaseState: '01 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BOTE2ZTM4ZWQtNjBmZi00YWY0LThkYWUtNTY5MTlkN2EyYTFhXkEyXkFqcGdeQXVyNTI5NjIyMw@@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '103',
        runtimeStr: '103 mins',
        plot: 'The film explores the assassination of Ninoy Aquino on August 21, 1983, three years before the events of Maid in Malacañang, and how the Marcoses were accused of as those responsible for killing him.',
        contentRating: '',
        imDbRating: '4.6',
        imDbRatingCount: '257',
        metacriticRating: '',
        genres: 'Drama',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Darryl Yap',
        directorList: [
          {
            id: 'nm9443913',
            name: 'Darryl Yap',
          },
        ],
        stars: 'Cesar Montano, Isko Moreno, Ruffa Gutierrez, Cristine Reyes',
        starList: [
          {
            id: 'nm0599004',
            name: 'Cesar Montano',
          },
          {
            id: 'nm1372876',
            name: 'Isko Moreno',
          },
          {
            id: 'nm1389654',
            name: 'Ruffa Gutierrez',
          },
          {
            id: 'nm1817740',
            name: 'Cristine Reyes',
          },
        ],
      },
      {
        id: 'tt27042557',
        title: 'Come Out in Jesus Name',
        fullTitle: 'Come Out in Jesus Name (2023)',
        year: '2023',
        releaseState: '13 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BNDFlZmZjNzEtMjNjNy00YzMyLThiYzYtYjE4NDFkMzg1NDM0XkEyXkFqcGdeQXVyMTAyMDgxNDgx._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '90',
        runtimeStr: '90 mins',
        plot: 'Following a startling chain of events, the most controversial pastor in America, Greg Locke, took a 180-degree turn from his mainstream religious traditions and led his church into ... See full summary',
        contentRating: '',
        imDbRating: '6',
        imDbRatingCount: '37',
        metacriticRating: '',
        genres: 'Documentary',
        genreList: [
          {
            key: 'Documentary',
            value: 'Documentary',
          },
        ],
        directors: 'Ed Lamberg, Tim Romero',
        directorList: [
          {
            id: 'nm2366060',
            name: 'Ed Lamberg',
          },
          {
            id: 'nm5000273',
            name: 'Tim Romero',
          },
        ],
        stars: 'Greg Locke, Isaiah Saldivar, Alexander Pagani, Taisha Locke',
        starList: [
          {
            id: 'nm12537545',
            name: 'Greg Locke',
          },
          {
            id: 'nm14627289',
            name: 'Isaiah Saldivar',
          },
          {
            id: 'nm6960399',
            name: 'Alexander Pagani',
          },
          {
            id: 'nm14627291',
            name: 'Taisha Locke',
          },
        ],
      },
      {
        id: 'tt26427249',
        title: 'The House of No Man',
        fullTitle: 'The House of No Man (2023)',
        year: '2023',
        releaseState: '22 Jan 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BMTlmYTFkNTMtYWMyYy00NTdlLWEwZTctOWJlYzYzYmQ5OGJlXkEyXkFqcGdeQXVyNDc0Njc1NTY@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '102',
        runtimeStr: '102 mins',
        plot: 'Mrs. Nu (Le Giang) is a domineering matriarch who runs her three-generational household the same way she runs her successful crab noodle soup stall. In short, she runs a tight ship in all ... See full summary',
        contentRating: '',
        imDbRating: '6.3',
        imDbRatingCount: '202',
        metacriticRating: '',
        genres: 'Drama',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Tran Thanh',
        directorList: [
          {
            id: 'nm8328802',
            name: 'Tran Thanh',
          },
        ],
        stars: 'Huynh Uyen An, Le Giang, Song Luan, Ngoc Giau Nghe Si Uu Tu',
        starList: [
          {
            id: 'nm14491064',
            name: 'Huynh Uyen An',
          },
          {
            id: 'nm10703308',
            name: 'Le Giang',
          },
          {
            id: 'nm9227190',
            name: 'Song Luan',
          },
          {
            id: 'nm8531199',
            name: 'Ngoc Giau Nghe Si Uu Tu',
          },
        ],
      },
      {
        id: 'tt26750250',
        title: 'Mitran Da Naa Chalda',
        fullTitle: 'Mitran Da Naa Chalda (2023)',
        year: '2023',
        releaseState: '08 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BOTdlNjk3MGYtMjE5NC00MGQzLTgyMjktZjA5MTkwMTQxNjg2XkEyXkFqcGdeQXVyMTUwMjM5Njk1._V1_Ratio0.7943_AL_.jpg',
        runtimeMins: '124',
        runtimeStr: '124 mins',
        plot: 'An underdog guy who is always bullied during his childhood days because of his stammering. He dropped out of school in his early years, but he learned a lot about legal and court cases ... See full summary',
        contentRating: '',
        imDbRating: '7.4',
        imDbRatingCount: '36',
        metacriticRating: '',
        genres: 'Comedy, Drama',
        genreList: [
          {
            key: 'Comedy',
            value: 'Comedy',
          },
          {
            key: 'Drama',
            value: 'Drama',
          },
        ],
        directors: 'Pankaj Batra',
        directorList: [
          {
            id: 'nm3870994',
            name: 'Pankaj Batra',
          },
        ],
        stars: 'Gippy Grewal, Tania, Raj Shoker, Renu Kaushal',
        starList: [
          {
            id: 'nm3993149',
            name: 'Gippy Grewal',
          },
          {
            id: 'nm10406540',
            name: 'Tania',
          },
          {
            id: 'nm12231305',
            name: 'Raj Shoker',
          },
          {
            id: 'nm13433104',
            name: 'Renu Kaushal',
          },
        ],
      },
      {
        id: 'tt16426096',
        title: 'Therapy Dogs',
        fullTitle: 'Therapy Dogs (2022)',
        year: '2022',
        releaseState: '17 Mar 2023',
        image:
          'https://m.media-amazon.com/images/M/MV5BZmRlMzA3YTctZDMzMC00YzlmLWI2MjQtYmQ2YTEyNTFhNDE4XkEyXkFqcGdeQXVyNjI3MTk3OTE@._V1_Ratio0.6699_AL_.jpg',
        runtimeMins: '83',
        runtimeStr: '83 mins',
        plot: 'A chronicle of the last year of high school as two friends set out to make the ultimate senior video.',
        contentRating: '',
        imDbRating: '7.4',
        imDbRatingCount: '53',
        metacriticRating: '84',
        genres: 'Drama, Comedy',
        genreList: [
          {
            key: 'Drama',
            value: 'Drama',
          },
          {
            key: 'Comedy',
            value: 'Comedy',
          },
        ],
        directors: 'Ethan Eng',
        directorList: [
          {
            id: 'nm9216162',
            name: 'Ethan Eng',
          },
        ],
        stars: 'Justin Morrice, Ethan Eng, Kevin Tseng, Kyle Peacock',
        starList: [
          {
            id: 'nm11795626',
            name: 'Justin Morrice',
          },
          {
            id: 'nm9216162',
            name: 'Ethan Eng',
          },
          {
            id: 'nm13215567',
            name: 'Kevin Tseng',
          },
          {
            id: 'nm4001822',
            name: 'Kyle Peacock',
          },
        ],
      },
      {
        id: 'tt1396481',
        title: 'The Toledo Report',
        fullTitle: 'The Toledo Report (2009)',
        year: '2009',
        releaseState: '27 Aug 2010',
        image:
          'https://m.media-amazon.com/images/M/MV5BMjFlZDQzNjctYjM2Yi00ZmJmLTlhMTgtODUzMzQxN2U1NjIyXkEyXkFqcGdeQXVyNjk1Njg5NTA@._V1_Ratio0.6890_AL_.jpg',
        runtimeMins: '87',
        runtimeStr: '87 mins',
        plot: 'A series of 15 prints inspired by "A Report for an Academy" by Franz Kafka, provokes this look at the life of the artist and social activist Francisco Toledo.',
        contentRating: '',
        imDbRating: '7.5',
        imDbRatingCount: '40',
        metacriticRating: '',
        genres: 'Documentary',
        genreList: [
          {
            key: 'Documentary',
            value: 'Documentary',
          },
        ],
        directors: 'Albino Alvarez',
        directorList: [
          {
            id: 'nm1188463',
            name: 'Albino Alvarez',
          },
        ],
        stars: 'Dawn Ades, Germaine Gomez Haro, Francisco Toledo',
        starList: [
          {
            id: 'nm4915169',
            name: 'Dawn Ades',
          },
          {
            id: 'nm10969624',
            name: 'Germaine Gomez Haro',
          },
          {
            id: 'nm2418377',
            name: 'Francisco Toledo',
          },
        ],
      },
    ])
    onMounted(() => {
      //   axios.get('https://imdb-api.com/en/API/InTheaters/k_4zq1ilzi')
      //     .then((result)=>{
      //       console.log('reslut',result.data.items);
      //       result.data.items.forEach(element => {
      //       apiList.value.push(element);
      //       });
      //       console.log('api',apiList);
      //     })
      //     .catch(error => {
      //         console.log(error)
      //         loading.value = false
      //     })
    })
    const router = useRouter()
    function toDetail (id)  {
      console.log('loggggg',id);
      router.push({
          name: 'movdetail',
          params: {id: id}
      })
    }
    return {
      apiList,
      toDetail,
    }
  },
}
</script>

<style lang="less" scoped>
.PopularmovCom {
  color: #edaa54;
  width: 95%;
  margin: auto;
}
h3 {
  // margin-left: 60px;
}
img {
  height: 430px;
  width: 280px;
}
.my-movtitle {
  width: 70%;
  overflow: hidden; /* 隐藏容器溢出内容 */
  display: -webkit-box; /* 将容器设置为块级弹性容器 */
  -webkit-box-orient: vertical; /* 设置块级容器的方向为垂直方向 */
  -webkit-line-clamp: 2; /* 显示两行文本 */
}
</style>