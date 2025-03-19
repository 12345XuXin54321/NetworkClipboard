#!/bin/bash

npm install webpack codemirror bootstrap
npm run build

BOOTSTRAP_PATH='node_modules/bootstrap/dist'
cp $BOOTSTRAP_PATH/css/bootstrap.min.css static/
cp $BOOTSTRAP_PATH/css/bootstrap.min.css.map static/
cp $BOOTSTRAP_PATH/js/bootstrap.min.js static/
cp $BOOTSTRAP_PATH/js/bootstrap.min.js.map static/
