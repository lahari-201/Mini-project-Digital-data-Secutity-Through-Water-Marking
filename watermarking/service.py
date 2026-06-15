from watermarking.beans import PostBean
from watermarking.models import LikeOrDisLikeModel, CommentModel, PostModel, RegistrationModel
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from PyPDF2 import PdfFileMerger, PdfFileReader, PdfFileWriter
from watermarking.constants import document_path
import time

def getPostBeanById(postid):

    post=PostModel.objects.get(id=postid)
    dname=str(post.document)
    print("dname",dname)
    tokens=dname.split("\\")
    print(tokens,type(tokens))
    print(tokens[-1])
    post.document =tokens[-1]
    print("document name:",post.document)
    comments = CommentModel.objects.filter(post=post.id)
    likes = 0
    dislikes = 0

    for likeordislike in LikeOrDisLikeModel.objects.filter(post=post.id):

        if int(likeordislike.status) == 0:
            dislikes = dislikes + 1
        elif int(likeordislike.status) == 1:
            likes = likes + 1

    print(post.username,post.document)
    return PostBean(post, comments, likes, dislikes)

def getAllPosts():

    posts = []

    for post in PostModel.objects.all().order_by('-datetime'):
        posts.append(getPostBeanById(post.id))

    return posts

def getAllPostsBySearch(keyword):

    posts = []

    for post in PostModel.objects.order_by('-datetime'):
        if keyword in post.title or keyword in post.username:
            posts.append(getPostBeanById(post.id))

    return posts


def handle_uploaded_file(f):
    with open(document_path + f.name, 'wb+') as destination:
        for chunk in f.chunks():
            destination.write(chunk)

def create_watermark_both(content,pdf_file,markimg):

    watermark=document_path+"mark.pdf"
    pdf_file=document_path+pdf_file
    markimg=document_path+markimg

    print("locations",watermark,pdf_file,markimg)

    # The default size is 21cm*29.7cm
    c = canvas.Canvas(watermark)

    c.setFillAlpha(0.1)
    c.drawImage(markimg, 0,750, width=150, height=50)

    # Move coordinate origin (the bottom left of the coordinate system is (0,0))
    c.translate(10 * cm, 5 * cm)
    # Set font
    c.setFont("Helvetica", 80)

    c.rotate(45)
    # Specify fill color
    c.setFillColorRGB(0.6, 0, 0)
    # Set transparency, 1 is opaque
    c.setFillAlpha(0.1)
    # Draw a few texts, pay attention to the effect of coordinate system rotation
    c.drawString(100, 200, content)

    # Close and save the pdf file
    c.save()

    resultfile=str(int(time.time()))+".pdf"
    merged =document_path+resultfile

    with open(pdf_file, "rb") as input_file, open(watermark, "rb") as watermark_file:
        input_pdf = PdfFileReader(input_file)
        watermark_pdf = PdfFileReader(watermark_file)
        watermark_page = watermark_pdf.getPage(0)

        output = PdfFileWriter()

        for i in range(input_pdf.getNumPages()):
            pdf_page = input_pdf.getPage(i)
            pdf_page.mergePage(watermark_page)
            output.addPage(pdf_page)

        with open(merged, "wb") as merged_file:
            output.write(merged_file)

    return merged


def create_watermark_text(content,pdf_file):

    watermark=document_path+"mark.pdf"
    pdf_file=document_path+pdf_file

    # The default size is 21cm*29.7cm
    c = canvas.Canvas(watermark)
    # Move coordinate origin (the bottom left of the coordinate system is (0,0))
    c.translate(10 * cm, 5 * cm)

    # Set font
    c.setFont("Helvetica", 80)

    c.rotate(45)
    # Specify fill color
    c.setFillColorRGB(0.6, 0, 0)
    # Set transparency, 1 is opaque
    c.setFillAlpha(0.1)
    # Draw a few texts, pay attention to the effect of coordinate system rotation
    c.drawString(100, 200, content)

    # Close and save the pdf file
    c.save()

    resultfile=str(int(time.time()))+".pdf"
    merged =document_path+resultfile

    with open(pdf_file, "rb") as input_file, open(watermark, "rb") as watermark_file:
        input_pdf = PdfFileReader(input_file)
        watermark_pdf = PdfFileReader(watermark_file)
        watermark_page = watermark_pdf.getPage(0)

        output = PdfFileWriter()

        for i in range(input_pdf.getNumPages()):
            pdf_page = input_pdf.getPage(i)
            pdf_page.mergePage(watermark_page)
            output.addPage(pdf_page)

        with open(merged, "wb") as merged_file:
            output.write(merged_file)

    return merged

def create_watermark_image(pdf_file,markimg):

    watermark=document_path+"mark.pdf"
    pdf_file=document_path+pdf_file
    markimg=document_path+markimg

    print("locations",watermark,pdf_file,markimg)

    c = canvas.Canvas(watermark)
    # Move coordinate origin (the bottom left of the coordinate system is (0,0))
    c.setFillAlpha(0.1)
    c.drawImage(markimg,0,750, width=150, height=50)

    # Close and save the pdf file
    c.save()

    resultfile=str(int(time.time()))+".pdf"
    merged =document_path+resultfile

    with open(pdf_file, "rb") as input_file, open(watermark, "rb") as watermark_file:
        input_pdf = PdfFileReader(input_file)
        watermark_pdf = PdfFileReader(watermark_file)
        watermark_page = watermark_pdf.getPage(0)

        output = PdfFileWriter()

        for i in range(input_pdf.getNumPages()):
            pdf_page = input_pdf.getPage(i)
            pdf_page.mergePage(watermark_page)
            output.addPage(pdf_page)

        with open(merged, "wb") as merged_file:
            output.write(merged_file)

    return merged