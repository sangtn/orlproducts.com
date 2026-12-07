---
title: "How to Share an MRI or CT Scan Without Your Personal Details"
seoTitle: "How to Share an MRI or CT Scan Without Your Personal Details"
description: "DICOM files carry your name, birth date and IDs, sometimes burned into the image. When to remove them, when not to, and how to check before you send."
kind: guide
app: raykin
published: 2026-12-07T02:15:00Z
hashtags: ["#MRI", "#DICOM", "#SecondOpinion", "#PatientPrivacy", "#MedicalImaging", "#Raykin"]
hero: /assets/posts/share-mri-for-second-opinion-privately/hero.svg
heroAlt: "A scan with a patient name and birth date passes through a filter and comes out with the personal details removed, ready to share"
heroCaption: "The pictures stay the same. The name, IDs and birth date come out."
readMinutes: 6
insightRows: [86, 87]
appPitch: "Raykin Clean Share makes a copy of a scan without names, IDs or birth dates, shifts the dates, and flags text burned into the images for you to cover before you send it. Share it as a ZIP, images, a video or a second-opinion PDF packet. Raykin has no account and no servers, so nothing passes through us. It is for viewing and learning only, not for diagnosis."
---

**Short answer:** first decide who you're sending it to. A new doctor or hospital giving you a formal second opinion needs to know it's your scan, so send it with your details through their own upload or records process. Remove personal details when you share with family, a friend who works in medicine, an online community or a teacher. To do that properly you need to clear the DICOM header (name, birth date, patient ID, accession number, sometimes the hospital and referring doctor) and check the images themselves for text burned into the pixels.

## What a DICOM file says about you

Every DICOM image carries a header, a block of text fields that travels with the picture. Depending on the hospital, it can include:

- your full name, birth date, sex and age
- patient ID and medical record number
- the date and time of the scan, and the accession number for that visit
- the hospital name, the scanner model and serial number, and the referring doctor

Taking a screenshot or a phone photo of the screen avoids the header, but it also throws away the actual image data, so another doctor can't scroll, measure or adjust contrast. Sharing the files keeps the data and also sends every one of those fields.

## The part people miss: burned-in text

Some images have text drawn directly into the pixels: ultrasound images very often do, and so do some X-rays, screen captures and scanned films. Header cleaning can't remove that, because it isn't in the header. It's part of the picture. Always look at every series before you send, and cover or crop any name or date you can read on the image.

## When not to remove your details

- **A formal second opinion.** The receiving hospital has to match the images to you, and they'll ask for your identity anyway. Use their records request or upload portal.
- **Your own medical record transfers.** Hospital to hospital, let them handle it.
- **Anything where the date matters.** If you remove or shift dates, note the real interval somewhere ("follow-up 6 months after the first scan") so it isn't lost.

## When to remove them

- Posting in a patient community or forum to ask what a series is.
- Sending to a relative or friend who works in healthcare and wants to look informally.
- Using images for teaching or a presentation.
- Anything that may be forwarded on, or stored somewhere you don't control.

## How to check a cleaned copy

1. Open the cleaned files in a viewer and look at the header or "tags" view. Name, birth date, ID and accession number should be empty or replaced.
2. Scroll through every series and look for burned-in text, especially in ultrasound and in the first or last images of a series.
3. Check the file and folder names. Some exports name the folder after the patient.
4. Send the cleaned copy, not the original folder.

<figure class="op-shot"><img src="/assets/images/raykin/shot-share.jpg" alt="Raykin share sheet with options for key images, a whole visit or a whole person, sent to a doctor for a second opinion with personal info removed" loading="lazy" width="390" height="847"><figcaption>Choose what to share and who it's for, and Raykin prepares the right copy.</figcaption></figure>

## How I handle it in Raykin

I build Raykin at ORIENTPRO. Its Clean Share option makes a copy without names, IDs or birth dates, shifts the dates, and flags text burned into the images so you can cover it before sending. You can send a ZIP, images, a short video or a PDF packet meant for a second opinion. Because Raykin has no account and no servers, the scan goes straight from your device to the person you choose. I still recommend the four checks above, whatever tool you use. And whatever comes back, discuss it with your own doctor. Raykin is for viewing and learning, not diagnosis.

Sources: [DICOM PS3.15 Annex E: Attribute Confidentiality Profiles](https://dicom.nema.org/medical/dicom/current/output/chtml/part15/chapter_e.html) · [HHS: Guidance on de-identification under HIPAA](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html)
