import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import VLKit

// vlkit gallery: every component on one page.
VWindow {
	id: window
	objectName: "gallery"
	width: 760
	height: 520
	visible: true
	title: "VLKit gallery"

	RowLayout {
		anchors.fill: parent
		anchors.margins: 16
		spacing: 16

		VPanel {
			title: "Sidebar"
			Layout.preferredWidth: 220
			Layout.fillHeight: true

			ColumnLayout {
				anchors.fill: parent
				spacing: Theme.spacing
				VLabel { text: "Normal text" }
				VLabel { text: "Muted text"; kind: "muted" }
				VLabel { text: "Faint text"; kind: "faint" }
				Item { Layout.fillHeight: true }
			}
		}

		ColumnLayout {
			Layout.fillWidth: true
			Layout.fillHeight: true
			spacing: 12

			VLabel { text: "VLKit"; kind: "title" }
			VTextField { objectName: "field"; placeholderText: "Type something…"; Layout.fillWidth: true }
			RowLayout {
				spacing: Theme.spacing
				VButton { text: "Normal"; onClicked: window.toast("Normal clicked") }
				VButton { objectName: "primary"; text: "Primary"; kind: "primary"; onClicked: window.toast("Primary clicked") }
				VButton { text: "Danger"; kind: "danger"; onClicked: window.toast("Danger clicked") }
				VButton { text: "Subtle"; subtle: true }
				VButton { text: "Disabled"; enabled: false }
			}
			VPanel {
				title: "Raised panel"
				raised: true
				Layout.fillWidth: true
				Layout.fillHeight: true
				Flow {
					anchors.fill: parent
					spacing: 6
					Repeater {
						model: [["accent", Theme.accent], ["ok", Theme.ok], ["warn", Theme.warn],
							["error", Theme.error], ["check", Theme.check]]
						Rectangle {
							width: 90; height: 28; radius: Theme.radius
							color: modelData[1]
							Text { anchors.centerIn: parent; text: modelData[0]; color: "#101722"; font.pixelSize: Theme.fontSmall }
						}
					}
				}
			}
		}
	}
}
