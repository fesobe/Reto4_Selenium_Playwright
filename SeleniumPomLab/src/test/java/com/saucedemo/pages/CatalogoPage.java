package com.saucedemo.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;
import java.time.Duration;

public class CatalogoPage {

    private static final String url_catalogo = "https://www.demoblaze.com/";
    private WebDriver driver;
    private WebDriverWait wait;

    // Localizadores
    //private By productTitle    = By.cssSelector("#product-form > h1");
    //private By productPrice    = By.cssSelector("span.product-price");
    //private By addToCartButton = By.tagName("#tbodyid > div.row > div > a");
    private By addToCartButton = By.cssSelector("a.btn-success");

    public CatalogoPage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(15));
    }

    public void navegar_catalogo() {
        driver.get(url_catalogo);
        //wait.until(ExpectedConditions.presenceOfElementLocated(By.tagName("//a[contains(text(),'Nexus 6')]")));
        wait.until(ExpectedConditions.presenceOfElementLocated(By.xpath("//a[contains(text(),'Nexus 6')]")));        
    }

    public void click_producto(String producto) {
        //By objeto = By.xpath("//a[text()='Nexus 6']");
        //By objeto = By.cssSelector("a[href=\"prod.html?idp_=3\"]");
        //WebElement opcion = wait.until(ExpectedConditions.elementToBeClickable(objeto));
        //opcion.click();

        String xpathDinamico = String.format("//a[@class='hrefch' and text()='%s']", producto);
        By objeto = By.xpath(xpathDinamico);
        WebElement opcion = wait.until(ExpectedConditions.elementToBeClickable(objeto));
        opcion.click();
    }

    public void clickAddToCart() {
        // Scroll al botón y clic via JS para evitar bloqueos de overlays
        // Esperar a que el botón "Add to cart" sea visible y clickeable
        WebElement button = wait.until(
            ExpectedConditions.visibilityOfElementLocated(addToCartButton)
        );
        // Desplazamiento y clic seguro vía JavaScript
        ((JavascriptExecutor) driver).executeScript(
            "arguments[0].scrollIntoView({block: 'center'});", button
        );
        ((JavascriptExecutor) driver).executeScript("arguments[0].click();", button);

        // NOTA: DemoBlaze maneja una alerta nativa de JavaScript al agregar al carrito.
        // Esperamos a que la alerta aparezca y la aceptamos para cerrar el flujo.
        wait.until(ExpectedConditions.alertIsPresent());
        driver.switchTo().alert().accept();

        // Esperar que el contador del carrito sea mayor a 0 (AJAX completado)
        /*wait.until(driver -> {
            try {
                String text = driver.findElement(cartCount).getText().trim();
                // El contador puede ser "(1)" o "1"
                String digits = text.replaceAll("[^0-9]", "");
                return !digits.isEmpty() && Integer.parseInt(digits) > 0;
            } catch (Exception e) {
                return false;
            }
        });*/
    }    
}
