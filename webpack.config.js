const path = require('path');

module.exports = {
  mode: 'production',
  entry : './scripts/preview.js',
  output : {
    path: path.resolve(__dirname, 'cdn/'),
    filename: 'preview.js',
    clean: false
  }
}