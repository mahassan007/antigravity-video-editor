# Bundled fonts

| Family | Folder | Suggested use |
| --- | --- | --- |
| Inter | inter/ | English and Roman Hinglish captions, weight 600–700 |
| DM Sans | dmsans/ | English captions, labels and callouts |
| Noto Nastaliq Urdu | notonastaliqurdu/ | Urdu captions and headings, weight 400–700 |
| Noto Naskh Arabic | notonaskharabic/ | Alternate Urdu/Arabic captions with a more compact layout |

Each folder contains the original variable TTF and OFL.txt from google/fonts. Keep license files alongside redistributed fonts. Source directories are https://github.com/google/fonts/tree/main/ofl/ followed by the folder name.

Generate font-preview.html during setup with local @font-face rules for each TTF, samples in English, Urdu and Roman Hinglish, and mixed English/Urdu numerals. Display every family at caption and heading sizes. Use the same rendering engine as the final graphics when checking a selected family.

Sample Urdu text — آپ کی ویب سائٹ کی رفتار کیوں اہم ہے؟
Mixed sample — آپ کی website پر 404 errors موجود ہیں۔
Roman sample — Aapki website ki speed kyun important hai?

Jameel Noori Nastaleeq is a user-supplied option. Its font binary is not bundled here. Ask for an available installed copy or local file when selected, and verify its actual appearance before rendering.
