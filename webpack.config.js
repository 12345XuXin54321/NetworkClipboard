const path = require("path");
module.exports = {
  mode: "production",
  entry: "./index.js",
  output: {
    path: path.resolve(__dirname, "./static"),
    filename: "main.js",
    libraryTarget: "umd",
    globalObject: "this",
    library: "ClipUI"
  }
};
