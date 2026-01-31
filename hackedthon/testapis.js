import axios from "axios"
import FormData from "form-data"
import fs from "fs"

const AI_BASE_URL = "http://127.0.0.1:8000"

/* -----------------------------
   CALL /embed
------------------------------ */
async function embedImage(imagePath) {
  const form = new FormData()
  form.append("image", fs.createReadStream(imagePath))

  const res = await axios.post(
    `${AI_BASE_URL}/embed`,
    form,
    {
      headers: form.getHeaders()
    }
  )

  return res.data.embedding
}

/* -----------------------------
   CALL /compare
------------------------------ */
async function compareEmbeddings(queryEmbedding, candidates) {
  const res = await axios.post(
    `${AI_BASE_URL}/compare`,
    {
      query_embedding: queryEmbedding,
      candidates
    }
  )

  return res.data
}

/* -----------------------------
   TEST FLOW
------------------------------ */
async function runTest() {
  try {
    console.log("Embedding LOST image...")
    const lostEmbedding = await embedImage("./lost.jpg")

    console.log("Embedding FOUND images...")
    const found1Embedding = await embedImage("./found1.jpg")
    const found2Embedding = await embedImage("./found2.jpg")

    const foundItems = [
      {
        uid: "FOUND_001",
        embedding: found1Embedding
      },
      {
        uid: "FOUND_002",
        embedding: found2Embedding
      }
    ]

    console.log("Comparing LOST → FOUND...")
    const results = await compareEmbeddings(
      lostEmbedding,
      foundItems
    )

    console.log("MATCH RESULTS:")
    console.log(results)
  } catch (err) {
    console.error("ERROR:")
    console.error(err.response?.data || err.message)
  }
}

runTest()
