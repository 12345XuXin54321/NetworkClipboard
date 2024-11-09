import { basicSetup, EditorView } from "codemirror"
import { cpp } from '@codemirror/lang-cpp'
import { oneDark } from '@codemirror/theme-one-dark';

let gl_view = null

export function CodeEditor() {
  if (gl_view != null) {
    return gl_view;
  }
  let myTheme = EditorView.theme({
    '.cm-content, .cm-gutter': {
      minHeight: '50vh',
      overflow: 'auto',
    },
  })
  gl_view = new EditorView({
    extensions: [
      basicSetup,
      cpp(),
      oneDark,
      myTheme,
    ],
    parent: document.getElementById("clipboard_code_editor")
  })
  return gl_view;
}

export function SendClip() {
  var url = "/send_clip"
  var httpRequest = new XMLHttpRequest();
  httpRequest.open('POST', url, true);
  httpRequest.setRequestHeader("Content-type", "application/json");
  httpRequest.onreadystatechange = function () {
    if (httpRequest.readyState == 4 && httpRequest.status == 200) {
      var json = httpRequest.responseText;
      // console.log(json);
    }
  }

  var obj = { "data": gl_view.state.doc.toString() };
  // console.log(obj);

  httpRequest.send(JSON.stringify(obj));
}

export function GetClip() {
  var url = "/get_clip"
  var httpRequest = new XMLHttpRequest();
  httpRequest.open('POST', url, true);
  httpRequest.setRequestHeader("Content-type", "application/json");
  httpRequest.onreadystatechange = function () {
    if (httpRequest.readyState == 4 && httpRequest.status == 200) {
      var json = httpRequest.responseText;
      var text = JSON.parse(json)['data'];
      // console.log(text);
      gl_view.dispatch({
        changes: { from: 0, to: gl_view.state.doc.length, insert: text }
      })
    }
  }

  var obj = {};
  httpRequest.send(JSON.stringify(obj));
}