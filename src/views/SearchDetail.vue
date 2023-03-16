<template>
  <dic>
    <el-form :model="form">
      <el-form-item>
        <el-input class="search-input" size="large" v-model="searchMessage" placeholder="Search you interest movie"/>
        <router-link to="searchDetail">
          <el-button class="search-button" type="primary" color="#1d1d1d" @click="onSubmit">Search</el-button>
        </router-link>
      </el-form-item>
    </el-form>
  </dic>
  <div class="whole-list">

    <!--  Use for statement at here with Django  -->
    <el-row>

      <div class="each-card">
        <el-col>
          <!-- Add image at here -->
          <img
              src="../static/testimg.png" class="image-card"
          />
        </el-col>
        <el-col>
          <!-- Add title at here -->
          <router-link to="movieDetail">
            <el-link type="primary" class="movie-title">JoJo no Kimyô na Bôken</el-link>
          </router-link>
        </el-col>

        <p class="movie-describe">
          In an accident, Jonathan (voiced by Xingjin Kazuyuki)'s father Sir Joe Star (voiced by Masashi Sugawara)
          was rescued by the strange boy Diobrando (voiced by Zian Wuren), and the kind Sir took in Dio who claimed
          to be helpless. , the latter officially entered the door of the Joestar family as an adopted son. In the
          eyes of others, Dior is an excellent and upright boy, but only Jonathan, who has experienced Dior's cruel
          bullying, knows that behind Dior's glamorous mask, there is an evil heart hidden. Sure enough, as he grew
          older, Dior began to covet the huge family property of the Joestar family. Inadvertently, Dior discovered
          the stone ghost mask that can make people stronger. In order to gain more wealth and power, Dior put on
          the mask without hesitation. After becoming a terrifying vampire, Dio began a crazy revenge on the Joestar
          family. In order to avenge his father and the whole family, Jonathan began to practice the Ripple Qigong,
          which is the only one that can defeat vampires. Facing powerful enemies and their henchmen, can Jonathan
          win the final victory?
        </p>

      </div>
    </el-row>

    <el-row>

      <div class="each-card">
        <el-col>
          <!-- Add image at here -->
          <img
              src="../static/test2.png" class="image-card"
          />
        </el-col>
        <el-col>
          <!-- Add title at here -->
          <router-link to="movdetail/tt17663992">
            <el-link type="primary" class="movie-title" >SCREAM 6</el-link>
          </router-link>
        </el-col>

        <p class="movie-describe">
          In the next installment, the survivors of the Ghostface killings leave Woodsboro behind and start a fresh
          chapter in New York City.
        </p>

      </div>
    </el-row>

    <el-row>

      <div class="each-card">
        <el-col>
          <!-- Add image at here -->
          <img
              src="../static/test3.png" class="image-card"
          />
        </el-col>
        <el-col>
          <!-- Add title at here -->
          <router-link to="movieDetail">
            <el-link type="primary" class="movie-title">
              Batman Returns
            </el-link>
          </router-link>
        </el-col>

        <p class="movie-describe">
          While Batman deals with a deformed man calling himself the Penguin wreaking havoc across Gotham with the help
          of a cruel businessman, a female employee of the latter becomes the Catwoman with her own vendetta.
        </p>

      </div>
    </el-row>

  </div>


</template>

<script>
export default {
  data() {
    return {
      searchMessage: "",
    };
  },

  methods: {
    onSubmit() {
      console.log(this.searchMessage);
    },
  },
}

</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Raleway');
@import url('https://fonts.googleapis.com/css2?family=Ubuntu');

.search-input {
  margin-top: 10px;
  margin-left: 27%;
  width: 40%;
}


.search-button {
  width: 140px;
  height: 40px;
  font-size: 20px;
  margin-right: 40%;
  margin-left: 40%;
  margin-top: 10px;
  border-width: 2px;
  border-color: #dd5239;
  font-family: "Orbitron", "sans-serif";
}


.whole-list {
  position: absolute;
  margin-top: 80px;
  margin-left: 25%;
  width: 39%;
  padding-bottom: 20px;
}

.each-card {
  margin-bottom: 45px;
  width: 100%;
  background-color: #3d3f41;
  border-style: solid;
  border-color: aqua;
  border-width: 3px;

}

/*Should change the image into 4:3 at back end*/
.image-card {
  position: relative;
  padding: 15px;
  height: 300px;
  margin-left: 1px;
  float: left;

}

.movie-title {
  font-family: "Raleway", "sans-serif";
  color: #ffffff;
  font-size: 23px;
  margin-top: 10px;
  float: left;
}

.movie-describe {
  font-family: "Raleway", "sans-serif";
  color: #ffffff;
  font-size: 13px;
  margin-top: 50px;
  margin-left: 8px;
  text-align: left;

}
</style>