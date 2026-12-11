import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import VLKit

VWindow {
	id: window
	visible: true
	width: 900
	height: 600
	title: "__TITLE__"

	Connections {
		target: app
		function onMessage(text) { window.toast(text) }
	}

	ColumnLayout {
		anchors.fill: parent
		anchors.margins: 16
		spacing: 12

		VLabel { text: "__TITLE__"; kind: "title" }

		RowLayout {
			Layout.fillWidth: true
			spacing: Theme.spacing
			VTextField {
				id: input
				objectName: "input"
				Layout.fillWidth: true
				placeholderText: "New item…"
				onAccepted: addButton.clicked()
			}
			VButton {
				id: addButton
				objectName: "addButton"
				text: "Add"
				kind: "primary"
				onClicked: { app.add(input.text); input.clear() }
			}
		}

		VPanel {
			title: "Items (" + app.items.length + ")"
			Layout.fillWidth: true
			Layout.fillHeight: true

			ListView {
				id: list
				objectName: "list"
				anchors.fill: parent
				clip: true
				spacing: 4
				model: app.items
				delegate: Rectangle {
					required property string modelData
					required property int index
					width: ListView.view.width
					height: 34
					radius: Theme.radius
					color: hover.hovered ? Theme.panelRaised : "transparent"
					HoverHandler { id: hover }
					RowLayout {
						anchors.fill: parent
						anchors.leftMargin: 8
						VLabel { text: modelData; Layout.fillWidth: true }
						VButton { text: "Remove"; kind: "danger"; subtle: true; onClicked: app.remove(index) }
					}
				}
				VLabel {
					anchors.centerIn: parent
					visible: list.count === 0
					text: "Nothing yet. Add something above."
					kind: "faint"
				}
			}
		}
	}
}
