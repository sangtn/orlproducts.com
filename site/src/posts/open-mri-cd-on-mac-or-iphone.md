---
title: "How to Open a Hospital MRI or CT CD on a Mac or iPhone"
seoTitle: "How to Open a Hospital MRI or CT CD on a Mac or iPhone"
description: "The viewer on a hospital imaging CD is usually a Windows program that won't run on a Mac. How to get the DICOM files off the disc and open them anyway."
kind: guide
app: raykin
published: 2026-12-07T02:14:00Z
hashtags: ["#MRI", "#CTScan", "#DICOM", "#MedicalImaging", "#MacTips", "#Raykin"]
hero: /assets/posts/open-mri-cd-on-mac-or-iphone/hero.svg
heroAlt: "A hospital CD is copied to a Mac and the scan opens as slices on an iPhone, with no Windows program needed"
heroCaption: "The images on the disc are standard DICOM files. Only the viewer program is the problem."
readMinutes: 7
insightRows: [82, 83, 84, 85]
appPitch: "Raykin opens the scans hospitals hand you, from a CD, a USB drive, a ZIP file, a DICOMDIR or a hospital QR code, on iPhone, iPad and Mac. On a Mac it copies the disc first and never runs programs from it. It sorts scans into people and visits, explains in plain language what each series is, and keeps everything on your device. It is for viewing and learning only, not for diagnosis."
---

**Short answer:** the disc almost always contains two things: the scan images as standard DICOM files, and a viewer program for Windows (an .exe). The program won't run on a Mac, but the images are fine. Copy the whole disc to a folder, then open that folder in a DICOM viewer that runs on macOS or iOS. If your Mac has no disc drive, use an external USB drive or ask the hospital for a download link or a USB stick instead.

This comes up all the time: someone gets home from an MRI with a CD, puts it in a Mac, double-clicks "viewer.exe" and nothing happens. The scan is there, just in a format the disc's own program assumes you'll open on Windows.

## What is actually on the disc

Open the disc in Finder and you will usually see something like this:

| What you see | What it is |
| --- | --- |
| `DICOMDIR` | An index file listing every image on the disc and how they group into series |
| A `DICOM` folder (or folders named with numbers) | The images themselves, often files with no extension at all |
| `autorun.inf`, `viewer.exe`, `setup.exe` | The Windows viewer. Ignore these on a Mac |
| A PDF or HTML report | Sometimes the radiologist's report, sometimes just instructions |

The files with no extension are the part you want. They look broken in Finder because macOS doesn't know what they are, but they are standard medical images that any DICOM viewer can read.

## Step 1: Get the files off the disc

1. Insert the CD. If your Mac has no drive, an external USB DVD drive works (Apple's USB SuperDrive or any generic one).
2. Create a new folder on your Mac, for example "MRI knee 2026-11".
3. Select everything on the disc and copy it into that folder. Copy the whole disc, including DICOMDIR, so the viewer can rebuild the series in the right order.
4. Eject the disc and keep it somewhere safe. It is your original.

Don't run anything from the disc on any computer you're not sure about. You don't need to.

## Step 2: Open the folder in a Mac or iPhone viewer

Any DICOM viewer for macOS will open that folder. Free options such as Horos and Weasis are built for professionals and expect you to know the terms. There are also viewers made for patients that explain what you are looking at.

To view on iPhone or iPad, put the folder in iCloud Drive or zip it and AirDrop it to yourself, then open it from the Files app in a DICOM viewer.

## If it still won't open

- **The disc asks for a password or only shows a .exe.** Some hospitals use encrypted or proprietary discs. Call the imaging department and ask for an unencrypted copy, a USB stick, or a link to their patient portal.
- **You only see a few images.** Some MRI studies have thousands of images across many series. Make sure you copied everything and opened the DICOMDIR or the top folder, not one subfolder.
- **The disc is unreadable.** Discs scratch and age. The hospital keeps the original study and can usually burn a new one or send it electronically.

## Keep the report in mind

The images on the disc are not a diagnosis. The radiologist's written report is, and it is what your doctor will go by. Looking at your own scan is a good way to understand what the report talks about, but it is easy to misread normal anatomy as a problem. Bring your questions to your doctor rather than drawing conclusions from the pictures.

<figure class="op-wide"><img src="/assets/images/raykin/shot-mac.jpg" alt="Raykin on Mac showing a family library of CT, X-ray, MRI and ultrasound studies sorted by person" loading="lazy" width="1600" height="1000"><figcaption>Raykin on a Mac, with each person's scans sorted into visits.</figcaption></figure>

## The viewer I built for this

I build Raykin at ORIENTPRO, and the hospital CD on a Mac is the exact problem it started with. On a Mac you insert the disc, and Raykin copies it first and never runs programs from it. It also opens ZIP files, USB drives, DICOMDIR and hospital QR codes on iPhone and iPad. It sorts scans into people and visits, and a plain-language Series Explainer tells you what an MRI sequence or CT series is for. Everything stays on your device. It is a viewer for patients and families, for learning, not a diagnostic tool.

<figure class="op-shot"><img src="/assets/images/raykin/hero.jpg" alt="Raykin on iPhone showing an axial chest CT slice with a slider to scroll through the series" loading="lazy" width="390" height="847"><figcaption>Scrolling through a CT series on iPhone.</figcaption></figure>

Sources: [DICOM standard: what DICOM is](https://www.dicomstandard.org/about-home) · [RadiologyInfo.org, for patients](https://www.radiologyinfo.org/) · [Horos (free macOS DICOM viewer)](https://horosproject.org/)
