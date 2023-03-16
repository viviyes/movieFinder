<template>
  <div class="textbox">
    <div class="movie-title">
      Batman Returns
    </div>
    <div class="movie-subtitle">
      Rating
    </div>
    <div class="movie-content">
      <div class="demo-rate-block">
        <span class="demonstration">Overview</span>
        <el-rate v-model="overviewRate" :colors="colors" />
      </div>
      <div class="demo-rate-block">
        <span class="demonstration">Script structure</span>
        <el-rate v-model="scriptRate" :colors="colors" />
      </div>
      <div class="demo-rate-block">
        <span class="demonstration">Visual Imagery</span>
        <el-rate v-model="visualRate" :colors="colors" />
      </div>
      <div class="demo-rate-block">
        <span class="demonstration">Editing</span>
        <el-rate v-model="editingRate" :colors="colors" />
      </div>

    </div>

    <div class="movie-subtitle">
      Storyline
    </div>
    <div class="movie-content">
      Batman and Robin are back working side-by-side to stop the villains of Gotham City, but is there tension appearing
      between them, especially when one villainess who calls herself Poison Ivy can make anyone fall in love with
      her...literally. Along with Poison Ivy, the icy Mr. Freeze is freezing anything which gets in his way from
      achieving his goal.
    </div>


    <div class="movie-subtitle">User Review</div>
    <div class="movie-content">I saw this movie upon it's release in 1997 I was just six years old and honestly I loved
      it so much I even had a Batman & Robin movie poster in my room that I got for attending the movies opening day. I
      got the movie on VHS for my birthday after it was released and I watched it pretty much every weekend at least
      twice but now that the movie is over twenty years old and I'm an adult with much better taste in movies I thought
      I'd watch the movie again on Blu Ray and give a review on my nostalgic experience and see if my opinion on the
      movie has changed much over the years.
    </div>
    <div class="movie-subtitle">Details</div>
    <div class="movie-content">
      <div class="my-list">
        Director: Joel Schumacher
      </div>
      <div class="my-list">
        Writers: Bob Kane(Batman characters)Akiva Goldsman
      </div>
      <div class="my-list">
        Stars: Arnold Schwarzenegger George ClooneyChris O'Donnell
      </div>
      <div class="my-list">
        Release date: June 20, 1997 (United States)
      </div>
      <div class="my-list">
        Countries of origin: United States United Kingdom
      </div>
      <div class="my-list">
        Production companies: Warner Bros.PolyGram Filmed Entertainment
      </div>
      <div class="my-list">
        Filming locations: Montréal, Québec, Canada
      </div>
      <div class="my-list">
        Official sites: Official Facebook Warner Bros. (United States)
      </div>

    </div>
    <div class="movie-subtitle">Professional Review</div>
    <div class="movie-content">
      Batman & Robin was really beyond over the top, the costumes were a bit silly and the story was just too family
      friendly. This is Batman, the Dark Knight, it's not meant to be this bright and so crazy. I couldn't believe Joel
      did this, I really wish I could get past this, I know he's going to get a bad rap for this film for the rest of
      his career. The acting was just stupid and not true to Batman at all. The problem here was that the story and
      setting just had nothing to do with what Batman truly is and was just an excuse to spend stupid money. Please,
      don't watch this film if you love Batman, or you'll be sorry.
    </div>

  </div>

</template>

<script>
export default {
  data() {
    return {
      overviewRate: "",
      scriptRate:"",
      visualRate:"",
      editingRate:""
    };
  },
  name: "MovieDetail"
}
</script>

<style lang="less" scoped>
@import url('https://fonts.googleapis.com/css2?family=Raleway');
@import url('https://fonts.googleapis.com/css2?family=Ubuntu');
@import url('https://fonts.googleapis.com/css2?family=Orbitron');


.textbox {
  position: absolute;
  // margin-top: 510px;
}

.movie-title {
  text-align: left;
  color: whitesmoke;
  margin-bottom: 10px;
  margin-left: 14%;
  font-size: 45px;
  font-family: "Raleway", "sans-serif";
}

.movie-subtitle {
  text-align: left;
  color: whitesmoke;
  margin-bottom: 10px;
  margin-left: 14%;
  font-size: 30px;
  font-family: "Raleway", "sans-serif";
}

.movie-content {
  text-align: left;
  color: whitesmoke;
  margin-bottom: 45px;
  margin-left: 14%;
  margin-right: 14%;

  font-size: 16px;
  font-family: "Raleway", "sans-serif";
}

.my-list {
  width: 60%;
  border-bottom-color: #999998;
  border-bottom-style: solid;
  border-bottom-width: 1px;
  font-family: "Ubuntu", "Raleway", "sans-serif";

  padding: 3px;
}


// For Rating CSS
.demo-rate-block {
  padding: 30px 0;
  text-align: center;
  border-right: solid 1px var(--el-border-color);
  display: inline-block;
  width: 25%;
  box-sizing: border-box;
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
</style>