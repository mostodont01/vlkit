import QtQuick

// Text in the theme's colours.  kind: "normal", "muted", "faint" or "title"
Text {
	property string kind: "normal"

	color: kind === "muted" ? Theme.muted : kind === "faint" ? Theme.faint : Theme.text
	font.pixelSize: kind === "title" ? Theme.fontTitle : Theme.fontNormal
	font.bold: kind === "title"
	elide: Text.ElideRight
}
