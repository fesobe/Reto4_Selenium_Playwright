package com.saucedemo.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;
import java.time.Duration;
import java.util.List;
import java.util.stream.Collectors;

public class CartPage {

    private static final String CART_URL = "https://www.demoblaze.com/cart.html";

    private WebDriver driver;
    private WebDriverWait wait;

    // Localizadores
    private By placeOrderButton = By.cssSelector("button[data-target='#orderModal']");
    private By nameField        = By.id("name");
    private By countryField     = By.id("country");
    private By cityField        = By.id("city");
    private By cardField        = By.id("card");
    private By monthField       = By.id("month");
    private By yearField        = By.id("year");
    private By purchaseButton   = By.xpath("//button[text()='Purchase']");
    private By okSuccessButton  = By.cssSelector("button.confirm");

    public CartPage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(10));
    }

    public void navegar_al_carrito() {
        driver.get(CART_URL);
    }

    // Presiona el botón Place Order para iniciar con el proceso de compra
    public void iniciar_place_order() {
        WebElement btnPlace = wait.until(ExpectedConditions.elementToBeClickable(placeOrderButton));
        btnPlace.click();
    }

    //Llenar el formulario de compra con los datos suministrados
    public void completar_formulario_compra(String name, String country, String city, String card, String month, String year) {
        // Esperar a que el primer campo del modal sea visible antes de escribir
        wait.until(ExpectedConditions.visibilityOfElementLocated(nameField)).sendKeys(name);
        
        driver.findElement(countryField).sendKeys(country);
        driver.findElement(cityField).sendKeys(city);
        driver.findElement(cardField).sendKeys(card);
        driver.findElement(monthField).sendKeys(month);
        driver.findElement(yearField).sendKeys(year);
    }    

    //Confirma la compra y cierra la ventana
    public void confirmar_compra() {
        driver.findElement(purchaseButton).click();
        
        // Esperar el botón 'OK' de la alerta SweetAlert de éxito y hacer clic
        WebElement btnOk = wait.until(ExpectedConditions.elementToBeClickable(okSuccessButton));
        btnOk.click();
    }
}
