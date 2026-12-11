import QtQuick

// A raised area with a border, e.g. a sidebar or a card. Optional title on top;
// children go below it (use anchors.fill: parent.contentArea or a Layout).
Rectangle {
	id: root

	property string title: ""
	property bool raised: false
	readonly property Item contentArea: content
	default property alias contents: content.data

	color: raised ? Theme.panelRaised : Theme.panel
	border.color: Theme.border
	radius: Theme.radius

	Text {
		id: header
		visible: root.title !== ""
		text: root.title
		color: Theme.muted
		font.pixelSize: Theme.fontSmall
		font.bold: true
		font.capitalization: Font.AllUppercase
		anchors { left: parent.left; right: parent.right; top: parent.top; margins: 10 }
		elide: Text.ElideRight
	}

	Item {
		id: content
		anchors {
			left: parent.left; right: parent.right; bottom: parent.bottom
			top: header.visible ? header.bottom : parent.top
			margins: 10
		}
	}
}
